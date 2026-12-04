"""The cut's own data, sent with an AI recipe request (plan A1/A5/A7).

Last Updated: 04 Dec 2026, 20:55 CET
Last Change: v0.10.6.3 - the cut file owns the probe temperature, methods and Swedish profile
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

MAX_PROFILE_CHARS = 600


def _whole_number(value: Any) -> Optional[int]:
    """Return the value as a whole number, or None when it is not a number."""
    if value is None or isinstance(value, bool):
        return None
    try:
        return int(round(float(value)))
    except (TypeError, ValueError):
        return None


def normalize_cut_context(raw: Any) -> Optional[Dict[str, Any]]:
    """Return a validated cut slice, or None when no cut was sent.

    A1: the cut file owns the probe temperature — the slice carries the band
    for the selected doneness, and the server overwrites whatever the model
    invents. A5: only method ids the cut's own files publish are kept. A7: the
    Swedish profile is truncated and only used when the output is Swedish.
    """
    if not isinstance(raw, dict):
        return None
    slug = str(raw.get("slug") or "").strip()
    if not slug:
        return None

    methods = []
    for method in raw.get("methods") or []:
        method_id = str(method).strip()
        if method_id and method_id not in methods:
            methods.append(method_id)

    profile = " ".join(str(raw.get("profile_sv") or "").split())
    if len(profile) > MAX_PROFILE_CHARS:
        profile = profile[: MAX_PROFILE_CHARS - 1].rstrip() + "…"

    doneness = raw.get("doneness")
    doneness = str(doneness).strip() if doneness else None

    # The server owns the conversion: a slice that carries only Celsius still
    # gets its Fahrenheit here, never from the model.
    target_c = _whole_number(raw.get("target_temp_c"))
    target_f = _whole_number(raw.get("target_temp_f"))
    if target_c is not None and target_f is None:
        target_f = int(round(target_c * 9 / 5 + 32))

    return {
        "slug": slug,
        "name": str(raw.get("name") or slug).strip(),
        "doneness": doneness,
        "target_temp_c": target_c,
        "target_temp_f": target_f,
        "methods": methods,
        "profile_sv": profile,
    }


def cut_target_band(cut_context: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """The cut's own probe band, or None when the slice carries no target."""
    if not cut_context:
        return None
    target_c = cut_context.get("target_temp_c")
    if target_c is None:
        return None
    target_f = cut_context.get("target_temp_f")
    if target_f is None:
        target_f = int(round(target_c * 9 / 5 + 32))
    return {
        "doneness": cut_context.get("doneness"),
        "target_temp_c": target_c,
        "target_temp_f": target_f,
    }


def allowed_method(cut_context: Optional[Dict[str, Any]], method: Any) -> Optional[str]:
    """Return the method id when the cut's files publish it, else None (A5)."""
    if not cut_context:
        return str(method).strip() if method else None
    method_id = str(method).strip() if method else ""
    if method_id and method_id in cut_context.get("methods", []):
        return method_id
    return None


def swedish_cut_profile(cut_context: Optional[Dict[str, Any]], language: str) -> str:
    """The cut's Swedish profile, only for Swedish output (A7)."""
    if not cut_context or language != "sv":
        return ""
    return str(cut_context.get("profile_sv") or "").strip()


def cut_context_directive(
    cut_context: Optional[Dict[str, Any]], language: str
) -> str:
    """The prompt block that pins the recipe to the cut (A1/A5/A7)."""
    if not cut_context:
        return ""
    lines = [
        "\nCUT CONTEXT (sent from the cut's own files):",
        f"The recipe is for the cut '{cut_context['name']}' ({cut_context['slug']}).",
    ]
    band = cut_target_band(cut_context)
    if band:
        doneness = f" at {band['doneness']}" if band.get("doneness") else ""
        lines.append(
            f"Probe target{doneness}: {band['target_temp_c']} °C "
            f"({band['target_temp_f']} °F). Use exactly this target and do NOT "
            "invent another temperature."
        )
    if cut_context.get("methods"):
        lines.append(
            "Set \"method\" to one of the cut's own cooking method ids: "
            + ", ".join(cut_context["methods"])
            + "."
        )
    profile = swedish_cut_profile(cut_context, language)
    if profile:
        lines.append(
            "Swedish name and terminology (terminology only — do NOT quote it as a "
            "block): " + profile
        )
    return "\n".join(lines)
