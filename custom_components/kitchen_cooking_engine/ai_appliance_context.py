"""The appliances the cook selected, sent with an AI recipe request.

An appliance registered without brand and model (the Ninja Combi is one) used to
reach the prompt as a blank name, and its modes never reached it at all: the panel
sent an id, the request carried the id, and the model answered with a generic oven
recipe that merely named the appliance. This block is built from the model data in
`appliances/` and `features/catalog.py`, so the model can use a real mode, inside
that mode's own range, instead of inventing one.

A cook who ticks several appliances has them at the same time, and said so: the
recipe is built around the primary one while the others do real work alongside it,
which is why every phase names the appliance that runs it.

Last Updated: 07 Dec 2026, 02:05 CET
Last Change: v0.10.8.9 - several selected appliances cook in parallel, each phase names its own
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

MAX_DESCRIPTION_CHARS = 110
MAX_EQUIPMENT_CHARS = 1800

# Modes that watch a cook rather than perform one: a probe is not a second oven.
MONITORING_MODES = {
    "temperature_probe",
    "ambient_temperature",
    "dual_temperature",
}


def appliance_display_name(appliance: Optional[Dict[str, Any]]) -> str:
    """The name a cook would read for this appliance.

    A registry entry may carry no brand and no model at all; its own name is then
    the only label there is, and it must never collapse to whitespace.
    """
    if not isinstance(appliance, dict):
        return ""
    name = str(appliance.get("name") or "").strip()
    brand_model = " ".join(
        str(appliance.get(field) or "").strip() for field in ("brand", "model")
    ).strip()
    return name or brand_model


def _appliances(appliance_info: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [
        appliance
        for appliance in ((appliance_info or {}).get("appliances") or [])
        if isinstance(appliance, dict) and appliance_display_name(appliance)
    ]


def cooking_appliances(appliance_info: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """The selected appliances that actually cook something.

    A probe-only entry stays in the equipment list, but it can never be counted as
    a second cooking appliance: two appliances "in parallel" means two pans on the
    go, not a pan and a thermometer.
    """
    cooks: List[Dict[str, Any]] = []
    for appliance in _appliances(appliance_info):
        modes = [str(mode) for mode in (appliance.get("features") or [])]
        if any(mode not in MONITORING_MODES for mode in modes):
            cooks.append(appliance)
    return cooks


def _mode_range(feature: Optional[Dict[str, Any]]) -> str:
    if not isinstance(feature, dict):
        return ""
    span = feature.get("temperature_range_c")
    if not isinstance(span, (list, tuple)) or len(span) != 2:
        return ""
    try:
        low, high = int(span[0]), int(span[1])
    except (TypeError, ValueError):
        return ""
    return f"{low}–{high} °C"


def _mode_label(appliance: Dict[str, Any], mode_id: str) -> str:
    feature = (appliance.get("feature_details") or {}).get(mode_id) or {}
    span = _mode_range(feature)
    return f"{mode_id} ({span})" if span else mode_id


def _special_mode_lines(appliance: Dict[str, Any]) -> List[str]:
    """The appliance's own combination modes, with what each one is for."""
    lines: List[str] = []
    for mode_id, feature in (appliance.get("feature_details") or {}).items():
        if not isinstance(feature, dict) or feature.get("type") != "special":
            continue
        display = str(feature.get("display_name") or mode_id).strip()
        parts = [str(feature.get("description") or "").strip()]
        span = _mode_range(feature)
        if span:
            parts.append(span)
        if feature.get("supports_probe"):
            parts.append("probe ok")
        detail = "; ".join(part for part in parts if part)
        if len(detail) > MAX_DESCRIPTION_CHARS:
            detail = detail[: MAX_DESCRIPTION_CHARS - 1].rstrip() + "…"
        lines.append(f"  - {mode_id} ({display})" + (f": {detail}" if detail else ""))
    return lines


def equipment_block(
    appliance_info: Optional[Dict[str, Any]], main_appliance_id: Optional[str] = None
) -> str:
    """One block naming every appliance's modes, or "" when none are registered.

    Only the modes the appliance's own entry publishes are listed, so an appliance
    that does not offer a mode cannot be told to use it, and the model has the
    ranges needed to keep a phase inside the mode it picked. With more than one
    cooking appliance the block says so, because a cook who ticked three of them
    expects three of them to be used.
    """
    cooks = cooking_appliances(appliance_info)
    parallel = len(cooks) > 1
    lines: List[str] = []
    for appliance in _appliances(appliance_info):
        name = appliance_display_name(appliance)
        is_primary = bool(main_appliance_id) and appliance.get(
            "appliance_id"
        ) == main_appliance_id
        if is_primary:
            label = " (PRIMARY — the main dish is cooked here)"
        elif appliance in cooks:
            label = " (also selected — cooks in parallel with the primary)"
        else:
            label = " (monitoring only — probe and temperature checks)"
        details = appliance.get("feature_details") or {}
        modes = [
            _mode_label(appliance, mode_id)
            for mode_id in (appliance.get("features") or [])
            if mode_id in details
        ] or list(appliance.get("features") or [])
        appliance_id = str(appliance.get("appliance_id") or "").strip()
        # The id is shown, not just the name: a phase has to name the appliance it
        # runs on, and a display name is not something the panel can route.
        id_part = f" [{appliance_id}]" if appliance_id else ""
        lines.append(f"- {name}{id_part}{label} — modes: " + ", ".join(modes) + ".")
        special = _special_mode_lines(appliance)
        if special:
            lines.append(
                "  Its own combination modes — prefer one for the main cooking step "
                "when it fits, and name it in that step:"
            )
            lines.extend(special)
    block = "\n".join(lines)
    if not block:
        return ""
    if parallel:
        block += (
            "\nThese appliances are on the counter at the same time. Plan the cooking "
            "so their work overlaps where that saves time."
        )
    if len(block) > MAX_EQUIPMENT_CHARS:
        block = block[: MAX_EQUIPMENT_CHARS - 1].rstrip() + "…"
    return block


def primary_appliance_rule(
    appliance_info: Optional[Dict[str, Any]], main_appliance_id: Optional[str]
) -> str:
    """The rule that keeps a recipe inside the appliance the cook selected."""
    if not main_appliance_id:
        return ""
    main = next(
        (
            appliance
            for appliance in _appliances(appliance_info)
            if appliance.get("appliance_id") == main_appliance_id
        ),
        None,
    )
    name = appliance_display_name(main)
    if not name:
        return ""
    if len(cooking_appliances(appliance_info)) > 1:
        return (
            "\nCRITICAL RULE — PRIMARY APPLIANCE:\n"
            f"The main dish is cooked in the {name}. Cook it with the {name}'s own modes "
            "as listed below and name the mode you use in the step that uses it. Do NOT "
            "write a generic oven recipe and merely put the appliance's name in it.\n"
            f"The {name} is not the only appliance in use: the other selected appliances "
            "do real work alongside it, so they must appear in the steps as well."
        )
    return (
        "\nCRITICAL RULE — PRIMARY APPLIANCE:\n"
        f"This recipe MUST be cooked in the {name} from start to finish. Cook with the "
        f"{name}'s own modes as listed below and name the mode you use in the step that "
        "uses it. Do NOT write a generic oven recipe and merely put the appliance's name "
        "in it.\n"
        f'Every entry in "phases" MUST set "mode" to one of the {name}\'s own mode ids, '
        "together with a temperature inside that mode's range."
    )


def parallel_appliances_rule(appliance_info: Optional[Dict[str, Any]]) -> str:
    """The rule that makes several selected appliances work at the same time."""
    cooks = cooking_appliances(appliance_info)
    if len(cooks) < 2:
        return ""
    names = ", ".join(appliance_display_name(appliance) for appliance in cooks)
    return (
        "\nCRITICAL RULE — PARALLEL COOKING:\n"
        f"The cook selected {len(cooks)} appliances that can cook at the same time: {names}. "
        "Build the recipe so independent work runs at the same time instead of one step "
        "after another: main dish in the primary appliance, a side on another, rice or a "
        "sauce in a third, started in the order that makes them finish together.\n"
        "Every instruction step MUST name the appliance it runs on and that appliance's "
        'own mode. Every entry in "phases" MUST carry "appliance_id", copied exactly from '
        "the id in square brackets for the appliance that runs it (never a display name "
        'or a shortened version), and a "mode" belonging to that appliance, with a '
        "temperature inside that mode's range. Say plainly when a step runs while "
        "another is still going."
    )


def compulsory_appliance_rule(
    appliance_info: Optional[Dict[str, Any]], compulsory_appliance_ids: Optional[List[str]]
) -> str:
    """Every recipe must use an appliance the cook starred in the ingredient list."""
    if not compulsory_appliance_ids:
        return ""
    names = [
        appliance_display_name(appliance)
        for appliance in _appliances(appliance_info)
        if appliance.get("appliance_id") in compulsory_appliance_ids
    ]
    names = [name for name in names if name]
    if not names:
        return ""
    return (
        "\nCRITICAL RULE — COMPULSORY APPLIANCE:\n"
        f"The cook marked {' and '.join(names)} as compulsory, so EVERY recipe must "
        "actually use it; a recipe that could be cooked without it is not a valid "
        "answer."
    )
