#!/usr/bin/env python3
"""Read a simulated recipe the way a cook would, and count what is missing.

The score stage in ``ai_recipe_sim.py`` checks the recipe against the app's own
data: the cut's methods and bands, the appliance's modes, the labels the cook
typed.  This module checks the other half, the one a machine can still see:

- does every ingredient the list names appear in a step,
- is there a cue ("tills ytan är ...", "när den når ...") or only a time,
- is there a reason in the step at all,
- does the prose read as cooking or as a control panel (mode ids in the steps),
- does the dish name a fat, an acid and two textures,
- does the rest time sit inside the cut's own rest band.

Nothing here judges taste.  Each flag is a question with a yes/no answer, so two
prompt arms can be compared without an opinion:

    python scripts/ai_recipe_review.py runs/r1 --arms now,head,old085

Last Updated: 07 Dec 2026
Last Change: first version - the cook's half of the yardstick
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List

REPO = Path(__file__).resolve().parents[1]
RECIPES = REPO / "custom_components" / "kitchen_cooking_engine" / "www" / "recipes"

# Words that only exist because an appliance has a mode by that name.  A recipe
# that says "välj läge 'combi_roast'" is describing a control panel, not food.
MODE_WORDS = (
    "combi_roast", "combi_crisp", "combi_bake", "combi_meal", "air_fry",
    "slow_cook", "pressure_cook", "pan_fry", "deep_fry", "sous_vide",
    "gratin_grill", "casserole_risotto", "reheat", "defrost",
)

CUE_WORDS = (
    "tills", "när ", "när den", "tills dess", "until", "när ytan", "tills ytan",
    "tills den", "tills köttet", "tills såsen", "gyllen", "brun", "mjuknar",
    "släpper", "ångar", "doftar", "knaprig", "krispig", "genomstekt",
)

REASON_WORDS = (
    "eftersom", "så att", "för att", "därför", "vilket ger", "ger en",
    "blir", "undvik", "risken", "annars", "ska inte", "behöver",
)

TEXTURE_WORDS = (
    "krispig", "knaprig", "frasig", "spröd", "mjuk", "krämig", "sammet",
    "saftig", "slät", "tuggmotstånd", "al dente", "crunch",
)

ACID_WORDS = (
    "citron", "lime", "vinäger", "ättika", "vin", "tomat", "yoghurt", "gräddfil",
    "svarta vinbär", "lingon", "tranbär", "senap", "kapris", "oliv", "fisksås",
    "tamarind", "miso", "kimchi", "surkål", "fil",
)

FAT_WORDS = (
    "smör", "olivolja", "olja", "grädde", "crème fraîche", "creme fraiche",
    "kokosmjölk", "fläsk", "bacon", "talg", "schalotten", "majonnäs",
)

SERVING_ONLY = re.compile(
    r"^(servera|lägg upp|njut|täck|ställ|sätt tillbaka|klart|färdigt)", re.I
)


def cut_leaf(slug: str) -> Dict[str, Any]:
    """The rest band and doneness the cut file itself states."""
    if not slug:
        return {}
    path = next(iter(RECIPES.rglob(f"{slug}.md")), None)
    if path is None:
        return {}
    text = path.read_text(encoding="utf-8")
    rest = re.search(r"rest_time_minutes:\s*(\d+)(?:\s*-\s*(\d+))?", text)
    carry = re.search(r"carryover_temp_c:\s*(\d+)", text)
    return {
        "rest": (int(rest.group(1)), int(rest.group(2) or rest.group(1))) if rest else None,
        "carryover": int(carry.group(1)) if carry else None,
        "method_note": bool(re.search(r"## Cut profile", text, re.I)),
    }


def _words(text: str) -> str:
    return " ".join(str(text).lower().split())


def review(report: Dict[str, Any], case: Dict[str, Any]) -> Dict[str, Any]:
    name = _words(report.get("name", ""))
    ingredients = [str(item) for item in report.get("ingredients", [])]
    steps = [str(step) for step in report.get("instructions", [])]
    joined = _words(" ".join(steps))
    blob = f"{name} {joined}"
    flags: List[Dict[str, str]] = []

    def flag(kind: str, detail: str) -> None:
        flags.append({"kind": kind, "detail": detail})

    # 1. The list and the method have to agree.
    for ingredient in ingredients:
        base = re.sub(r"^[\d.,]+\s*(g|kg|dl|cl|ml|l|msk|tsk|krm|st|stk|pcs)\s+", "", ingredient, flags=re.I)
        base = re.sub(r"\s*\(.*?\)", "", base).strip()
        key = _words(base).split(" ")[0] if base else ""
        if len(key) < 3:
            continue
        stem = key[: max(4, len(key) - 2)]
        if stem and stem not in joined and stem not in name:
            flag("orphan_ingredient", f"'{ingredient}' is listed but never used in a step")

    # 2. A step with only a clock is not a step a cook can follow.
    cued = 0
    for index, step in enumerate(steps, 1):
        low = _words(step)
        has_cue = any(word in low for word in CUE_WORDS) or "°c" in low
        if has_cue:
            cued += 1
        elif re.search(r"\d+\s*(min|minuter|timmar|h)\b", low):
            flag("uncued_time", f"step {index} gives a time and no cue: {step[:110]}")
        if not any(word in low for word in REASON_WORDS) and len(low) > 40:
            flag("no_reason", f"step {index} says what but not why: {step[:110]}")
        if SERVING_ONLY.match(low) and len(low) < 60:
            flag("filler_step", f"step {index} only serves: {step[:110]}")

    # 3. Mode ids belong in the phase list, not in the prose.
    for word in MODE_WORDS:
        if word in joined:
            flag("machine_prose", f"a step speaks the appliance's mode id '{word}'")
            break

    # 4. The plate: a fat, an acid, two textures.
    if ingredients:
        if not any(word in blob for word in FAT_WORDS):
            flag("no_fat", "no fat is named in the dish")
        if not any(word in blob for word in ACID_WORDS):
            flag("no_acid", "no acid is named in the dish")
        textures = {word for word in TEXTURE_WORDS if word in blob}
        if len(textures) < 2:
            flag("one_texture", f"{len(textures)} texture words: {', '.join(sorted(textures)) or 'none'}")

    # 5. Seasoning that appears in a step but not in the list.
    for seasoning in ("salt", "peppar"):
        if seasoning in joined and not any(seasoning in _words(item) for item in ingredients):
            flag("unlisted_seasoning", f"'{seasoning}' is used in a step but missing from the list")

    # 6. Rest and target against the cut's own numbers.
    leaf = cut_leaf(case.get("cut") or "")
    rest = re.search(r"(?:vila|låt vila|rest)[^.]{0,40}?(\d+)\s*(?:-\s*(\d+))?\s*(min|minuter)", joined)
    if leaf.get("rest") and rest:
        low, high = leaf["rest"]
        used = int(rest.group(1))
        if not low <= used <= max(high, low):
            flag("rest_outside_band", f"rests {used} min; the cut publishes {low}-{high} min")
    if leaf.get("rest") and not rest:
        flag("no_rest", "the cut's own rest band is never used")

    total = len(steps)
    return {
        "case": case.get("id"),
        "name": report.get("name"),
        "flags": flags,
        "flag_count": len(flags),
        "kinds": sorted({flag["kind"] for flag in flags}),
        "steps": total,
        "cued_steps": cued,
        "cue_ratio": round(cued / total, 2) if total else 0.0,
        "ingredients": len(ingredients),
    }


def collect(run: Path, arms: Iterable[str]) -> List[Dict[str, Any]]:
    cases = {case["id"]: case for case in json.loads((run / "cases.json").read_text())}
    rows: List[Dict[str, Any]] = []
    for arm in arms:
        for case_id, case in cases.items():
            path = run / arm / case_id / "report.json"
            if not path.exists():
                continue
            row = review(json.loads(path.read_text()), case)
            row["arm"] = arm
            rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run")
    parser.add_argument("--arms", required=True)
    parser.add_argument("--out", default="")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    arms = [part.strip() for part in args.arms.split(",") if part.strip()]
    rows = collect(Path(args.run), arms)
    if args.out:
        Path(args.out).write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    for arm in arms:
        arm_rows = [row for row in rows if row["arm"] == arm]
        if not arm_rows:
            continue
        kinds: Dict[str, int] = {}
        for row in arm_rows:
            for flag in row["flags"]:
                kinds[flag["kind"]] = kinds.get(flag["kind"], 0) + 1
        print(
            f"{arm:8} runs={len(arm_rows):2} flags={sum(row['flag_count'] for row in arm_rows):3} "
            f"cue_ratio={sum(row['cue_ratio'] for row in arm_rows) / len(arm_rows):.2f} "
            f"steps={sum(row['steps'] for row in arm_rows)}"
        )
        print("         " + ", ".join(f"{kind}={count}" for kind, count in sorted(kinds.items())))
        if args.verbose:
            for row in arm_rows:
                print(f"  - {row['case']}: {row['flag_count']} {row['kinds']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
