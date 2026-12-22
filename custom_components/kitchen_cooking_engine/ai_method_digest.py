"""The cut's researched technique, sent with an AI recipe request (plan A2).

Last Updated: 22 Dec 2026
Last Change: v0.10.6.7 - the method's own research file feeds the detail prompt
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

MAX_DIGEST_CHARS = 400
MAX_BULLETS = 3
MAX_BULLET_CHARS = 88

RECIPES_DIR = Path(__file__).parent / "www" / "recipes"

_index: Optional[Dict[Tuple[str, str], Path]] = None


def leaf_index() -> Dict[Tuple[str, str], Path]:
    """Map (cut slug, method id) to the research file that owns that pair.

    The leaves are the catalogue itself, so nothing is hand-kept here: the
    filename is `<slug>-<method>.md` and the slug never contains a hyphen.
    """
    global _index
    if _index is None:
        index: Dict[Tuple[str, str], Path] = {}
        if RECIPES_DIR.is_dir():
            for path in RECIPES_DIR.rglob("*.md"):
                slug, _, method = path.stem.rpartition("-")
                if slug and method:
                    index[(slug, method)] = path
        _index = index
    return _index


def _clean(text: str) -> str:
    """Drop markdown emphasis and collapse whitespace."""
    return " ".join(text.replace("**", "").replace("`", "").split())


def _shorten(line: str) -> str:
    """One digest bullet, short enough that three plus the source fit."""
    line = _clean(line)
    if len(line) > MAX_BULLET_CHARS:
        line = line[: MAX_BULLET_CHARS - 1].rstrip() + "…"
    return line


def _bullet_lines(text: str, marker: str) -> List[str]:
    """Return the bullet lines under the first line that carries `marker`.

    Legacy leaves state their targets as a plain line ("Target internal
    temperatures (grill):") followed by bullets, not as a heading, so the
    marker is matched anywhere in a line and the bullets are what follows.
    """
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if marker.lower() not in line.lower():
            continue
        found: List[str] = []
        for following in lines[index + 1:]:
            stripped = following.strip()
            if stripped.startswith("## "):
                break
            if stripped.startswith("-"):
                found.append(stripped)
            elif stripped and found:
                break
        if found:
            return found
    return []


def _section(text: str, heading: str) -> List[str]:
    """The lines under the `## <heading>` section, or an empty list."""
    out: Optional[List[str]] = None
    for line in text.splitlines():
        if line.startswith("## "):
            if out is not None:
                break
            if line.lower().startswith(heading.lower()):
                out = []
            continue
        if out is not None:
            out.append(line)
    return out or []


def _table_rows(lines: List[str]) -> List[List[str]]:
    """The data rows of the first markdown table in `lines` (no header)."""
    rows: List[List[str]] = []
    header_seen = False
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            if rows:
                break
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and all(set(cell) <= set("-: ") for cell in cells):
            continue
        if not header_seen:
            header_seen = True
            continue
        rows.append(cells)
    return rows


def _printed_figure(value: str) -> bool:
    """True when a table cell carries a real figure rather than a refusal."""
    low = (value or "").strip().lower()
    if not low:
        return False
    return not low.startswith(
        ("none", "no ", "not ", "pending", "—", "-", "n/a")
    )


def _consensus_bullets(text: str) -> List[str]:
    """Bullets from the `## Temperature consensus` table of a researched leaf.

    Columns: Source | Setting | Published core temperature | Tradition.
    Rows that publish no core figure are skipped.
    """
    bullets: List[str] = []
    for cells in _table_rows(_section(text, "## Temperature consensus")):
        if len(cells) < 4:
            continue
        source, core = re.sub(r"^\d+\.\s*", "", cells[0]), cells[2]
        if not _printed_figure(core):
            continue
        bullets.append(_shorten(f"- {core} — {source}"))
        if len(bullets) == MAX_BULLETS:
            break
    return bullets


def _evidence_bullets(text: str) -> List[str]:
    """Bullets from the `## Temperature evidence` table when the gate is not met.

    Columns: # | Record | Group | Pull or core figure | Served or rested figure | Numeric source.
    A record that prints a pull or core figure is used; otherwise its served
    figure; a record that prints neither is skipped.
    """
    bullets: List[str] = []
    for cells in _table_rows(_section(text, "## Temperature evidence")):
        if len(cells) < 6:
            continue
        record, pull, served = cells[1], cells[3], cells[4]
        figure = pull if _printed_figure(pull) else served
        if not _printed_figure(figure):
            continue
        bullets.append(_shorten(f"- {figure} — {record}"))
        if len(bullets) == MAX_BULLETS:
            break
    return bullets


def _stated_temperature_lines(text: str) -> List[str]:
    """Lines that start with "Target internal temperature" in simple leaves."""
    bullets: List[str] = []
    for line in text.splitlines():
        cleaned = _clean(line)
        if cleaned.lower().startswith("target internal temperature"):
            bullets.append(_shorten("- " + cleaned))
            if len(bullets) == MAX_BULLETS:
                break
    return bullets


def _temperature_bullets(text: str) -> List[str]:
    """Up to three temperature lines from any leaf format the catalogue uses."""
    legacy = [_shorten(b) for b in _bullet_lines(text, "Target internal temperatures")[:MAX_BULLETS]]
    if legacy:
        return legacy
    return (
        _consensus_bullets(text)
        or _evidence_bullets(text)
        or _stated_temperature_lines(text)
    )


def _source_line(text: str) -> str:
    """The leaf's own first citation, cleaned, or an empty string."""
    for line in text.splitlines():
        stripped = line.strip()
        low = stripped.lstrip("-* ").strip().lower()
        if not (low.startswith("inspired by") or low.startswith("source")):
            continue
        value = stripped
        if "**:" in value:
            value = value.split("**:", 1)[1]
        else:
            value = value.lstrip("-* ").split(":", 1)[-1]
        value = value.replace("**", "").split("(fetched")[0].strip().rstrip(".")
        if not value:
            continue
        return ("Source: " + value)[:120]
    return ""


def method_digest(cut_slug: str, method_id: str) -> str:
    """Return up to three researched technique lines for cut × method.

    Empty when the pair has no research file, so a request without one is
    unchanged (A2 acceptance).
    """
    if not cut_slug or not method_id:
        return ""
    path = leaf_index().get((cut_slug, method_id))
    if path is None:
        return ""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""

    bullets = _temperature_bullets(text)
    if not bullets:
        return ""

    source = _source_line(text)
    digest = "\n".join(bullets)
    if source:
        digest += f"\n{source}"
    if len(digest) > MAX_DIGEST_CHARS:
        digest = digest[: MAX_DIGEST_CHARS - 1].rstrip() + "…"
    return digest


def method_digest_directive(cut_context: Optional[Dict[str, Any]]) -> str:
    """The prompt block for A2, or an empty string when nothing is catalogued."""
    if not cut_context:
        return ""
    method = str(cut_context.get("method") or "").strip()
    if not method:
        methods = cut_context.get("methods") or []
        method = str(methods[0]).strip() if methods else ""
    digest = method_digest(str(cut_context.get("slug") or ""), method)
    if not digest:
        return ""
    return (
        f"\nCatalogued technique for {cut_context['slug']} × {method} "
        "(from the cut's research file):\n"
        f"{digest}\n"
        "Use it where it applies; do not invent temperatures that contradict it."
    )
