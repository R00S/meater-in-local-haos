#!/usr/bin/env python3
"""Run a complete AI recipe request without any AI provider.

The integration's own prompt builders are executed here, against the owner's
real appliance registry (fetched by the caller from
`/api/kitchen_cooking_engine/appliances`) and the catalogue in `www/recipes`.
The model's half is a text file, so a recipe can be produced by a person, by an
agent, or by the same agent twice with two prompt versions, and then measured
against the same data the app itself uses.

The point is not a nicer prompt: it is that "the recipe is bad" becomes a
reading, not an opinion. Every fact a check uses comes from a file in this repo
(the cut's own methods and bands, the appliance's own modes, the cook's own
labels), never from taste.

Stages, each reading what the previous one wrote:

    python scripts/ai_recipe_sim.py suggestion --out sim/a1 [--component DIR]
    python scripts/ai_recipe_sim.py detail     --out sim/a1 [--component DIR]
    python scripts/ai_recipe_sim.py score      --out sim/a1 [--component DIR]

`--component` exists so the same simulation can be run against an older checkout
(`git worktree add /tmp/kce-head HEAD`) and the two answers compared.

Last Updated: 07 Dec 2026, 08:40 CET
Last Change: v0.10.8.12 - a complete request, from prompt to scored recipe, with the model as a file
"""

from __future__ import annotations

import argparse
import importlib
import json
import re
import sys
import types
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO = Path(__file__).resolve().parents[1]
COMPONENT = REPO / "custom_components" / "kitchen_cooking_engine"
CATALOGUE = COMPONENT / "www" / "recipes"

MODES_WET = {"pressure_cook", "slow_cook", "steam", "boil", "simmer", "poach", "sous_vide"}

# The registry's mode names for the catalogue's method names. Only the methods
# that appear in this simulation's cut and side files, so the table stays short
# and each row is a naming fact, not a judgement about cooking.
METHOD_MODE_FAMILIES: Dict[str, set] = {
    "air_fryer": {"air_fry", "combi_crisp"},
    "oven_roast": {"oven", "roast", "bake", "convection", "combi_roast", "combi_bake"},
    "oven_bake": {"oven", "bake", "convection", "combi_bake"},
    "oven_broil": {"grill", "broil"},
    "grill": {"grill", "broil", "gratin_grill"},
    "pan_sear": {"sear", "pan_fry", "saute"},
    "pan_fry": {"pan_fry", "sear", "saute", "fry"},
    "saute": {"saute", "pan_fry", "sear"},
    "pressure_cooker": {"pressure_cook"},
    "slow_cooker": {"slow_cook"},
    "steam": {"steam"},
    "boil": {"boil"},
    "simmer": {"simmer"},
    "braise": {"pressure_cook", "slow_cook", "simmer", "casserole_risotto"},
}


# ---------------------------------------------------------------------------
# Loading the integration without Home Assistant
# ---------------------------------------------------------------------------


def _stub_home_assistant() -> None:
    """Enough of Home Assistant that the prompt modules import.

    Nothing in the simulation calls Home Assistant: the appliance data is the
    caller's fixture and the prompts are pure string building.
    """
    packages = {
        "homeassistant": [],
        "homeassistant.core": [],
        "homeassistant.helpers": [],
        "homeassistant.helpers.aiohttp_client": [],
        "homeassistant.components": [],
        "homeassistant.components.conversation": [],
        "homeassistant.config_entries": [],
        "homeassistant.util": [],
        "homeassistant.util.dt": [],
    }
    for name, path in packages.items():
        module = types.ModuleType(name)
        module.__path__ = path
        sys.modules.setdefault(name, module)

    sys.modules["homeassistant.core"].HomeAssistant = object
    sys.modules["homeassistant.config_entries"].ConfigEntry = object
    sys.modules["homeassistant.helpers.aiohttp_client"].async_get_clientsession = (
        lambda hass: None
    )
    sys.modules["homeassistant.components"].conversation = sys.modules[
        "homeassistant.components.conversation"
    ]
    sys.modules["homeassistant.components.conversation"].async_converse = (
        lambda *args, **kwargs: None
    )
    sys.modules["homeassistant.components.conversation"].ConversationResult = object
    sys.modules["homeassistant.components.conversation"].async_get_agent = (
        lambda *args, **kwargs: None
    )
    sys.modules["homeassistant.util.dt"].utcnow = lambda: None


def load_builder(component: Path):
    """Import `ai_recipe_builder` from `component` as a package module."""
    _stub_home_assistant()
    package_root = types.ModuleType("custom_components")
    package_root.__path__ = [str(component.parent)]
    package = types.ModuleType("custom_components.kitchen_cooking_engine")
    package.__path__ = [str(component)]
    sys.modules["custom_components"] = package_root
    sys.modules["custom_components.kitchen_cooking_engine"] = package
    for name in [key for key in sys.modules if key.startswith("custom_components.kitchen")]:
        sys.modules.pop(name, None)
    sys.modules["custom_components"] = package_root
    sys.modules["custom_components.kitchen_cooking_engine"] = package
    return importlib.import_module("custom_components.kitchen_cooking_engine.ai_recipe_builder")


def load_sibling(component: Path, module_name: str):
    return importlib.import_module(
        f"custom_components.kitchen_cooking_engine.{module_name}"
    )


def load_yardstick(module_name: str):
    """A measuring module from THIS checkout, whatever code the arm ran.

    The arm may be an older commit with no validator at all; the yardstick is
    always today's, so both arms are measured with the same instrument.
    """
    import importlib.util

    path = COMPONENT / f"{module_name}.py"
    spec = importlib.util.spec_from_file_location(f"kce_yardstick_{module_name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_labels(component: Path):
    """The label module, or a do-nothing stand-in for a checkout that predates it."""
    try:
        return load_sibling(component, "ai_ingredient_labels")
    except ModuleNotFoundError:
        return types.SimpleNamespace(
            locked_labels=lambda ingredients: [
                " ".join(str(item).split()) for item in ingredients or [] if str(item).strip()
            ],
            absent_labels=lambda entries, labels: [],
            restore_labels=lambda entries, labels: [str(entry) for entry in entries or []],
        )


# ---------------------------------------------------------------------------
# The kitchen and the cut, from the owner's data
# ---------------------------------------------------------------------------


def appliance_info_from_live(live: Dict[str, Any], component: Path) -> Dict[str, Any]:
    """The shape `_get_appliance_info` builds, from the live registry export."""
    catalog = _load_feature_catalog(component)
    info: Dict[str, Any] = {"appliances": [], "features": set()}
    for appliance in live.get("appliances", []):
        features = list(appliance.get("features") or [])
        types_by_name = appliance.get("feature_types") or {}
        notes_by_name = appliance.get("feature_notes") or {}
        details: Dict[str, Any] = {}
        for name in features:
            feature = catalog.get(name)
            detail: Dict[str, Any] = {
                "type": types_by_name.get(name, "standard"),
                "display_name": getattr(feature, "display_name", name) or name,
                "description": getattr(feature, "description", "") or "",
                "supports_probe": bool(getattr(feature, "supports_probe", False)),
            }
            span = getattr(feature, "temperature_range_c", None)
            if isinstance(span, (list, tuple)) and len(span) == 2:
                detail["temperature_range_c"] = [int(span[0]), int(span[1])]
            if notes_by_name.get(name):
                detail["notes"] = notes_by_name[name]
            details[name] = detail
        entry = {
            "appliance_id": appliance.get("id"),
            "name": appliance.get("name") or "",
            "brand": appliance.get("brand") or "",
            "model": appliance.get("model") or "",
            "features": features,
            "feature_details": details,
        }
        entry["display_name"] = entry["name"] or f"{entry['brand']} {entry['model']}".strip()
        info["appliances"].append(entry)
        info["features"].update(features)
    return info


def _load_feature_catalog(component: Path) -> Dict[str, Any]:
    """The catalogue's own CookingFeature objects, or {} when it cannot load."""
    try:
        if str(component) not in sys.path:
            sys.path.insert(0, str(component))
        module = types.ModuleType("kce_feature_catalog")
        module.__file__ = str(component / "features" / "catalog.py")
        source = (component / "features" / "catalog.py").read_text(encoding="utf-8")
        # The module edits sys.path itself and imports `appliances`, which is on
        # the component path we just added.
        exec(compile(source, module.__file__, "exec"), module.__dict__)
        return dict(module.FEATURE_CATALOG)
    except Exception as error:  # pragma: no cover - a fixture, not a feature
        print(f"warning: feature catalogue unavailable ({error}); modes carry no ranges")
        return {}


def cut_context_from_catalogue(slug: str, catalogue: Path = CATALOGUE) -> Optional[Dict[str, Any]]:
    """The slice the panel sends, built from the cut's own file."""
    path = next(iter(catalogue.rglob(f"{slug}.md")), None)
    if path is None:
        return None
    text = path.read_text(encoding="utf-8")
    block = re.search(r"<!--\s*KCE:CUT(.*?)-->", text, re.DOTALL)
    if not block:
        return None
    meta: Dict[str, Any] = {"methods": [], "doneness": []}
    current = None
    for line in block.group(1).splitlines():
        stripped = line.strip()
        if stripped.startswith("- ") and current:
            meta[current].append(stripped[2:].split(":")[0].strip())
            continue
        if ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key, value = key.strip(), value.strip()
        if key == "methods":
            meta["methods"] = []
            current = "methods"
        elif key == "doneness":
            meta["doneness"] = []
            current = "doneness"
        elif key in {"name", "name_sv", "name_da", "slug", "recommended_doneness"}:
            meta[key] = value
            current = None
        elif key in {"target_c", "target_f"} and current == "doneness":
            meta[key] = int(value)
            current = None
        else:
            current = None

    bands = re.findall(
        r"- name: (\w+)\s+target_c: (\d+)\s+target_f: (\d+)", block.group(1)
    )
    recommended = meta.get("recommended_doneness")
    band = next((b for b in bands if b[0] == recommended), bands[0] if bands else None)
    profile = ""
    profile_match = re.search(r"## Styckesprofil\s+(.*?)(?:\n## |\Z)", text, re.DOTALL)
    if profile_match:
        profile = " ".join(profile_match.group(1).split())[:600]
    return {
        "slug": slug,
        "name": meta.get("name_sv") or meta.get("name") or slug,
        "doneness": band[0] if band else None,
        "target_temp_c": int(band[1]) if band else None,
        "target_temp_f": int(band[2]) if band else None,
        "methods": meta.get("methods") or [],
        "profile_sv": profile,
    }


# ---------------------------------------------------------------------------
# Request and stages
# ---------------------------------------------------------------------------


DEFAULT_REQUEST: Dict[str, Any] = {
    "ingredients": ["Älgstek", "Potatis", "Kryddpeppar", "Salt"],
    "cooking_style": "comfort_food",
    "servings": 6,
    "complexity": 3,
    "language": "sv",
    "measurement_system": "se",
    "primary": "custom_crockpot_turbo_express",
    "secondaries": [
        "ninja_combi_ninja_combi",
        "delonghi_multifry_fh1394",
        "stovetop_induction",
        "meater_plus_meater+_(bt_proxy_meater_tip_temperature)",
    ],
    "cut": "moose_roast",
    "compulsory_appliances": [],
    "availability_mode": True,
}


def _builder_args(builder_module, request: Dict[str, Any], info: Dict[str, Any],
                  cut: Optional[Dict[str, Any]], component: Path) -> Dict[str, Any]:
    return {
        "ingredients": list(request["ingredients"]),
        "cooking_style": request["cooking_style"],
        "appliance_info": info,
        "main_appliance_id": request["primary"],
        "dietary_restrictions": None,
        "servings": request["servings"],
        "max_time_minutes": None,
        "complexity": request["complexity"],
        "cuisines": None,
        "language": request["language"],
        "measurement_system": request["measurement_system"],
        "compulsory_ingredients": [],
        "cooking_mode": "A",
        "shelf_items": [],
        "cuisine_context": None,
        "dish_seed": None,
        "ingredient_notes": None,
        "cut_context": cut,
        "compulsory_appliance_ids": request.get("compulsory_appliances") or [],
    }


def _appliance_ids(request: Dict[str, Any]) -> List[str]:
    return [request["primary"], *request.get("secondaries", [])]


def stage_suggestion(args) -> None:
    component = Path(args.component).resolve()
    builder_module = load_builder(component)
    labels_module = load_labels(component)
    info = appliance_info_from_live(json.loads(Path(args.appliances).read_text()), component)
    availability = {
        "appliances": [
            entry
            for entry in info["appliances"]
            if entry["appliance_id"] in set(_appliance_ids(args.request))
        ],
        "features": info["features"],
    }
    cut = cut_context_from_catalogue(args.request["cut"]) if args.request.get("cut") else None
    builder = builder_module.AIRecipeBuilder(hass=None)
    kwargs = _builder_args(builder_module, args.request, availability, cut, component)
    if "named_cuts" in builder._build_suggestion_prompt.__code__.co_varnames:
        kwargs["named_cuts"] = builder_module.catalogue_cuts(
            args.request["ingredients"], cut, args.request["language"]
        )
    prompt = builder._build_suggestion_prompt(**kwargs)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "suggestion.prompt.txt").write_text(prompt, encoding="utf-8")
    (out / "context.json").write_text(
        json.dumps(
            {
                "request": args.request,
                "cut": cut,
                "appliances": [
                    {"id": e["appliance_id"], "name": e["name"], "modes": e["features"]}
                    for e in availability["appliances"]
                ],
                "labels": labels_module.locked_labels(args.request["ingredients"]),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"wrote {out / 'suggestion.prompt.txt'} ({len(prompt)} chars)")


def stage_detail(args) -> None:
    component = Path(args.component).resolve()
    builder_module = load_builder(component)
    info = appliance_info_from_live(json.loads(Path(args.appliances).read_text()), component)
    availability = {
        "appliances": [
            entry
            for entry in info["appliances"]
            if entry["appliance_id"] in set(_appliance_ids(args.request))
        ],
        "features": info["features"],
    }
    cut = cut_context_from_catalogue(args.request["cut"]) if args.request.get("cut") else None
    out = Path(args.out)
    builder = builder_module.AIRecipeBuilder(hass=None)
    response = (out / "suggestion.response.txt").read_text(encoding="utf-8")
    suggestions = builder._parse_suggestions(response)
    suggestion = suggestions[args.pick]
    (out / "suggestion.chosen.json").write_text(
        json.dumps(
            {
                "name": suggestion.name,
                "description": suggestion.description,
                "main_ingredients": suggestion.main_ingredients,
                "cook_time_minutes": suggestion.cook_time_minutes,
                "required_appliances": suggestion.required_appliances,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    kwargs = {
        "main_appliance_id": args.request["primary"],
        "cooking_style": args.request["cooking_style"],
        "complexity": args.request["complexity"],
        "user_ingredients": args.request["ingredients"],
        "servings": args.request["servings"],
        "language": args.request["language"],
        "measurement_system": args.request["measurement_system"],
        "cut_context": cut,
    }
    if "compulsory_appliance_ids" in builder._build_detail_prompt.__code__.co_varnames:
        kwargs["compulsory_appliance_ids"] = args.request.get("compulsory_appliances") or []
    if "named_cuts" in builder._build_detail_prompt.__code__.co_varnames:
        kwargs["named_cuts"] = builder_module.catalogue_cuts(
            args.request["ingredients"], cut, args.request["language"]
        )
    prompt = builder._build_detail_prompt(suggestion, availability, **kwargs)
    (out / "detail.prompt.txt").write_text(prompt, encoding="utf-8")
    print(f"wrote {out / 'detail.prompt.txt'} ({len(prompt)} chars) for '{suggestion.name}'")


def stage_score(args) -> None:
    component = Path(args.component).resolve()
    builder_module = load_builder(component)
    problems_module = load_yardstick("ai_appliance_context")
    labels_module = load_yardstick("ai_ingredient_labels")
    info = appliance_info_from_live(json.loads(Path(args.appliances).read_text()), component)
    availability = {
        "appliances": [
            entry
            for entry in info["appliances"]
            if entry["appliance_id"] in set(_appliance_ids(args.request))
        ],
        "features": info["features"],
    }
    cut = cut_context_from_catalogue(args.request["cut"]) if args.request.get("cut") else None
    out = Path(args.out)
    builder = builder_module.AIRecipeBuilder(hass=None)
    chosen = json.loads((out / "suggestion.chosen.json").read_text(encoding="utf-8"))
    suggestion = builder_module.AIRecipeSuggestion(
        id="ai_recipe_1",
        name=chosen["name"],
        description=chosen["description"],
        cook_time_minutes=chosen["cook_time_minutes"],
        difficulty="medium",
        main_ingredients=chosen["main_ingredients"],
        required_appliances=chosen.get("required_appliances") or [],
    )
    detail = builder._parse_recipe_detail(
        (out / "detail.response.txt").read_text(encoding="utf-8"),
        suggestion,
        builder_module.normalize_cut_context(cut),
    )
    labels = labels_module.locked_labels(args.request["ingredients"])
    if hasattr(builder, "_settle_labels"):
        detail = builder._settle_labels(detail, labels)

    findings: List[Dict[str, str]] = []
    for problem in problems_module.phase_problems(
        availability, args.request["primary"], detail.phases
    ):
        findings.append({"kind": "equipment", "detail": problem})
    for label in labels_module.absent_labels(detail.ingredients, labels):
        findings.append(
            {"kind": "ingredient_label", "detail": f"ingredient list never carries '{label}'"}
        )

    modes = sorted({str(phase.mode) for phase in detail.phases})
    for phase in detail.phases:
        entry = next(
            (a for a in availability["appliances"] if a["appliance_id"] == phase.appliance_id),
            None,
        )
        if entry and str(phase.mode) not in entry["features"]:
            findings.append(
                {
                    "kind": "mode",
                    "detail": f"{entry['name']} has no mode '{phase.mode}'",
                }
            )

    declared = int(chosen["cook_time_minutes"] or 0)
    phase_minutes = sum(int(getattr(phase, "duration_minutes", 0) or 0) for phase in detail.phases)
    total = phase_minutes + int(detail.prep_time_minutes or 0)
    if declared and total and abs(declared - total) > 20:
        findings.append(
            {
                "kind": "time",
                "detail": f"declared {declared} min, phases+prep total {total} min",
            }
        )

    if cut:
        if detail.cooking_method and detail.cooking_method not in cut["methods"]:
            findings.append(
                {"kind": "method", "detail": f"method '{detail.cooking_method}' not published for {cut['slug']}"}
            )
        if not detail.cooking_method:
            findings.append(
                {
                    "kind": "method",
                    "detail": f"no method from the cut's own list ({', '.join(cut['methods'])})",
                }
            )
        if cut["target_temp_c"] and detail.target_temp_c:
            low, high = cut["target_temp_c"] - 6, cut["target_temp_c"] + 12
            if not low <= detail.target_temp_c <= high:
                findings.append(
                    {
                        "kind": "target",
                        "detail": f"target {detail.target_temp_c} °C, cut band centres {cut['target_temp_c']} °C",
                    }
                )

    wet = [phase for phase in detail.phases if str(phase.mode) in MODES_WET]
    if wet and len(wet) == len(detail.phases) and detail.phases:
        findings.append(
            {
                "kind": "technique",
                "detail": "every phase is a wet mode ("
                + ", ".join(sorted({str(p.mode) for p in wet}))
                + ") — nothing browns or crisps in this recipe",
            }
        )

    potato_leaf = cut_context_from_catalogue("roasted_potatoes")
    mentions_potato = any("potatis" in str(entry).lower() or "potato" in str(entry).lower()
                          for entry in detail.ingredients)
    # The dish name is where "rostad potatis" is promised; the phases are where
    # it is cooked. Both have to agree, and the potato cut's own methods say
    # which modes can keep that promise.
    claims_roast = bool(
        re.search(
            r"(rosta\w*|knaprig\w*|frasig\w*|crisp\w*)[^.]{0,24}potatis"
            r"|potatis[^.]{0,24}(rosta\w*|knaprig\w*|frasig\w*)",
            f"{detail.suggestion.name} {detail.suggestion.description}".lower(),
        )
    )
    if mentions_potato and claims_roast and potato_leaf:
        families = set()
        for method in potato_leaf["methods"]:
            families |= METHOD_MODE_FAMILIES.get(method, set())
        if families and not any(str(phase.mode) in families for phase in detail.phases):
            findings.append(
                {
                    "kind": "yardstick",
                    "detail": "the dish promises roasted potatoes; the potato cut publishes "
                    + ", ".join(potato_leaf["methods"])
                    + " (modes: "
                    + ", ".join(sorted(families))
                    + ") and no phase uses one of them",
                }
            )

    report = {
        "name": detail.suggestion.name,
        "appliances": [a["name"] for a in availability["appliances"]],
        "primary": args.request["primary"],
        "cut": cut["slug"] if cut else None,
        "cut_methods": cut["methods"] if cut else [],
        "phases": [
            {
                "appliance_id": phase.appliance_id,
                "mode": phase.mode,
                "temperature_c": phase.temperature_c,
                "duration_minutes": phase.duration_minutes,
            }
            for phase in detail.phases
        ],
        "declared_minutes": declared,
        "phase_minutes": phase_minutes,
        "target_temp_c": detail.target_temp_c,
        "method": detail.cooking_method,
        "ingredients": detail.ingredients,
        "instructions": detail.instructions,
        "findings": findings,
        "finding_count": len(findings),
    }
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        f"# {report['name']}",
        "",
        f"- appliance phases: {', '.join(f'{p.appliance_id or '(none)'}/{p.mode}' for p in detail.phases)}",
        f"- declared {declared} min, phases {phase_minutes} min, target {report['target_temp_c']} °C, method {report['method']}",
        f"- findings: {len(findings)}",
        "",
    ]
    lines += [f"- **{finding['kind']}** — {finding['detail']}" for finding in findings]
    lines += ["", "## Ingredients", *[f"- {entry}" for entry in detail.ingredients],
              "", "## Steps", *[f"{i}. {step}" for i, step in enumerate(detail.instructions, 1)]]
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[: 8 + len(findings)]))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["suggestion", "detail", "score"])
    parser.add_argument("--out", required=True)
    parser.add_argument("--component", default=str(COMPONENT))
    parser.add_argument("--appliances", default=str(REPO / "scripts" / "fixtures" / "appliances_live.json"))
    parser.add_argument("--request", default="")
    parser.add_argument("--pick", type=int, default=0)
    args = parser.parse_args()

    args.request = (
        json.loads(Path(args.request).read_text(encoding="utf-8"))
        if args.request
        else dict(DEFAULT_REQUEST)
    )
    {"suggestion": stage_suggestion, "detail": stage_detail, "score": stage_score}[
        args.stage
    ](args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
