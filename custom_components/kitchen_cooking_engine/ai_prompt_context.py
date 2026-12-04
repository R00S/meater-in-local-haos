"""Prompt context the server builds from the catalogue, not from the model.

Last Updated: 04 Dec 2026, 20:40 CET
Last Change: v0.10.6.9 - the picked ingredients' own cuisine notes reach the prompt (C2)
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

MAX_CHARS_PER_CUISINE = 600
MAX_SIGNATURES = 6
MAX_NOTES = 3
MAX_CHARS_PER_NOTE = 240


def cuisine_focus_lines(
    cuisine_slices: Optional[Iterable[Dict[str, Any]]],
    max_chars: int = MAX_CHARS_PER_CUISINE,
) -> List[str]:
    """One prompt line per cuisine: its description and signature rows.

    The panel sends the slice straight from the cuisine files
    (AI_CUISINE_DESCRIPTIONS / AI_CUISINE_INGREDIENTS). A cuisine without a
    description and without signatures produces no line, so a request without
    cuisines is byte-identical to before (plan C1).
    """
    lines: List[str] = []
    for entry in cuisine_slices or []:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get("name") or entry.get("id") or "").strip()
        if not name:
            continue

        description = " ".join(str(entry.get("description") or "").split())

        signatures: List[str] = []
        for signature in (entry.get("signatures") or [])[:MAX_SIGNATURES]:
            if not isinstance(signature, dict):
                continue
            ingredient = str(signature.get("name") or "").strip()
            if not ingredient:
                continue
            grade = str(signature.get("grade") or "signature").strip()
            signatures.append(f"{ingredient} ({grade})")

        parts = []
        if description:
            parts.append(description)
        if signatures:
            parts.append("Signature ingredients: " + ", ".join(signatures) + ".")
        if not parts:
            continue

        line = f"- {name}: " + " ".join(parts)
        if len(line) > max_chars:
            line = line[: max_chars - 1].rstrip() + "…"
        lines.append(line)
    return lines


def ingredient_note_lines(notes: Optional[Iterable[Dict[str, Any]]]) -> List[str]:
    """One prompt line per picked ingredient that the cuisine rows describe.

    Plan C2: the note explains why the ingredient belongs to the cuisine, so the
    model stops treating a chip as a bare word. Empty input means no block.
    """
    lines: List[str] = []
    for entry in notes or []:
        if not isinstance(entry, dict):
            continue
        name = " ".join(str(entry.get("name") or "").split())
        note = " ".join(str(entry.get("note") or "").split())
        if not name or not note:
            continue
        if len(note) > MAX_CHARS_PER_NOTE:
            note = note[: MAX_CHARS_PER_NOTE - 1].rstrip() + "…"
        lines.append(f"- {name}: {note}")
        if len(lines) >= MAX_NOTES:
            break
    return lines
