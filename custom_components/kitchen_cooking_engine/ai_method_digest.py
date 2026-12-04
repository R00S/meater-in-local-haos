"""The cut's researched technique, sent with an AI recipe request (plan A2).

Last Updated: 04 Dec 2026, 21:05 CET
Last Change: v0.10.6.7 - the method's own research file feeds the detail prompt
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

MAX_DIGEST_CHARS = 400
MAX_BULLETS = 3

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


def _bullet_lines(text: str, marker: str) -> List[str]:
    """Return the bullet lines under the first line that carries `marker`.

    The leaves state their targets as a plain line ("Target internal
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

    bullets = _bullet_lines(text, "Target internal temperatures")[:MAX_BULLETS]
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
