"""The appliance's own modes, sent with an AI recipe request.

An appliance registered without brand and model (the Ninja Combi is one) used to
reach the prompt as a blank name, and its modes never reached it at all: the panel
sent an id, the request carried the id, and the model answered with a generic oven
recipe that merely named the appliance. This block is built from the model data in
`appliances/` and `features/catalog.py`, so the model can use a real mode, inside
that mode's own range, instead of inventing one.

Last Updated: 07 Dec 2026, 01:20 CET
Last Change: v0.10.8.8 - the appliance's own modes and ranges reach the prompt
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

MAX_DESCRIPTION_CHARS = 110
MAX_EQUIPMENT_CHARS = 1600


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
    ranges needed to keep a phase inside the mode it picked. The primary appliance
    is marked, because the others are equipment the cook has to hand, not a
    replacement for the one the recipe is built around.
    """
    appliances = (appliance_info or {}).get("appliances") or []
    lines: List[str] = []
    for appliance in appliances:
        if not isinstance(appliance, dict):
            continue
        name = appliance_display_name(appliance)
        if not name:
            continue
        is_primary = bool(main_appliance_id) and appliance.get(
            "appliance_id"
        ) == main_appliance_id
        label = " (PRIMARY — the recipe is cooked in this one)" if is_primary else " (available, not the primary appliance)"
        details = appliance.get("feature_details") or {}
        modes = [
            _mode_label(appliance, mode_id)
            for mode_id in (appliance.get("features") or [])
            if mode_id in details
        ] or list(appliance.get("features") or [])
        lines.append(f"- {name}{label} — modes: " + ", ".join(modes) + ".")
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
    if len(block) > MAX_EQUIPMENT_CHARS:
        block = block[: MAX_EQUIPMENT_CHARS - 1].rstrip() + "…"
    return block


def primary_appliance_rule(
    appliance_info: Optional[Dict[str, Any]], main_appliance_id: Optional[str]
) -> str:
    """The rule that keeps a recipe inside the appliance the cook selected."""
    if not main_appliance_id:
        return ""
    appliances = (appliance_info or {}).get("appliances") or []
    main = next(
        (
            appliance
            for appliance in appliances
            if isinstance(appliance, dict)
            and appliance.get("appliance_id") == main_appliance_id
        ),
        None,
    )
    name = appliance_display_name(main)
    if not name:
        return ""
    return (
        "\nCRITICAL RULE — PRIMARY APPLIANCE:\n"
        f"This recipe MUST be cooked in the {name} from start to finish. Cook with the "
        f"{name}'s own modes as listed below and name the mode you use in the step that "
        "uses it. Do NOT write a generic oven recipe and merely put the appliance's name "
        "in it.\n"
        f'Every entry in "phases" MUST set "mode" to one of the {name}\'s own mode ids, '
        "together with a temperature inside that mode's range."
    )


def compulsory_appliance_rule(
    appliance_info: Optional[Dict[str, Any]], compulsory_appliance_ids: Optional[List[str]]
) -> str:
    """Every recipe must use an appliance the cook starred in the ingredient list."""
    if not compulsory_appliance_ids:
        return ""
    appliances = (appliance_info or {}).get("appliances") or []
    names = [
        appliance_display_name(appliance)
        for appliance in appliances
        if isinstance(appliance, dict)
        and appliance.get("appliance_id") in compulsory_appliance_ids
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
