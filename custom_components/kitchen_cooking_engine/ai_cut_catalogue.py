"""The catalogue as the yardstick an AI recipe is written and checked against.

The detail prompt used to carry three bullets of the *protein's* probe targets
and nothing else, so a dish could promise "rostad potatis" while the only
technique the model had ever seen was the roast's. The cut files in
`www/recipes/**/*.md` already say how each cut is cooked by which method, and
which of the appliance's own modes can do it; this module joins that data to the
request and to the answer.

Three things come out of here:

- `catalogue_cuts()` — every cut the cook actually named, not just the one the
  panel guessed, with the technique its own method leaves publish.
- `technique_directive()` — that technique as a prompt block.
- `surface_problems()` — the check afterwards: a dish that promises a roasted,
  crisp or grilled surface needs a phase in a mode the cut's own dry methods
  are run in.

The method-to-mode families are a join between two vocabularies the repository
owns: the method ids in `www/recipes` and the mode ids in `features/catalog.py`.
Nothing here states a temperature, a time or a technique of its own.

Last Updated: 07 Dec 2026, 09:20 CET
Last Change: v0.10.8.13 - the named cuts' techniques and their dry/wet mode families
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

RECIPES_DIR = Path(__file__).parent / "www" / "recipes"

MAX_CUTS = 3
MAX_METHODS_PER_CUT = 2
MAX_TECHNIQUE_CHARS = 480
MAX_DIRECTIVE_CHARS = 4200
# A leaf that says it has no research teaches nothing and would take the slot
# of one that does.
STUB_MARKERS = ("research pending", "no source recipes", "stub")

# Method id -> the appliance mode ids that can run it. Every key is a method id
# the tree publishes; every value is a mode id from features/catalog.py.
METHOD_MODE_FAMILIES: Dict[str, Tuple[str, ...]] = {
    "oven_roast": ("oven", "roast", "convection", "bake", "combi_roast", "combi_crisp", "combi_bake", "combi_meal"),
    "whole_roast": ("roast", "oven", "convection", "combi_roast"),
    "oven_bake": ("bake", "oven", "convection", "combi_bake"),
    "salt_bake": ("oven", "roast", "bake", "convection", "combi_roast", "combi_bake"),
    "oven_broil": ("broil", "grill", "gratin_grill"),
    "grill": ("grill", "broil", "gratin_grill", "sear"),
    "charcoal_grill": ("grill", "broil", "sear"),
    "air_fryer": ("air_fry", "combi_crisp", "fry", "deep_fry"),
    "pan_sear": ("sear", "pan_fry", "saute", "fry"),
    "pan_fry": ("pan_fry", "fry", "sear", "deep_fry"),
    "saute": ("saute", "pan_fry", "sear"),
    "smoker": ("smoker",),
    "braise": ("slow_cook", "simmer", "casserole_risotto"),
    "slow_cooker": ("slow_cook",),
    "pressure_cooker": ("pressure_cook",),
    "steam": ("steam", "combi_meal"),
    "boil": ("boil",),
    "poach": ("simmer", "poach"),
    "simmer": ("simmer",),
    "sous_vide": ("sous_vide",),
    "confit": ("slow_cook", "sous_vide", "oven", "convection"),
}

# Methods that put a crust, a crisp or a grill mark on the food.
DRY_METHODS = frozenset(
    {
        "oven_roast",
        "whole_roast",
        "oven_bake",
        "oven_broil",
        "grill",
        "charcoal_grill",
        "air_fryer",
        "pan_sear",
        "pan_fry",
        "saute",
        "smoker",
    }
)

SURFACE_STEMS = (
    "rosta|rostad|rostat|rostade|ugnsrostad|ugnsrostade|knaprig|knapriga|frasig|frasiga"
    "|grillad|grillat|grillade|gratinerad|gratinerade|brynt|brynta"
    "|roast|roasted|crispy|crisp|grilled|gratinated|browned|seared"
    "|ovnstegt|ovnstegte|sprød|sprøde|grillet|gratineret|brunet"
)
SURFACE_RE = re.compile(rf"\b(?:{SURFACE_STEMS})", re.IGNORECASE)

_index: Optional[List[Dict[str, Any]]] = None
_technique_cache: Dict[Tuple[str, str], str] = {}
_facts_cache: Dict[Tuple[str, str], Dict[str, Any]] = {}


def _normalize(value: Any) -> str:
    return " ".join(str(value or "").split()).lower()


def _cut_block(text: str) -> Optional[str]:
    match = re.search(r"<!--\s*KCE:CUT(.*?)-->", text, re.DOTALL)
    if not match:
        return None
    # "type: cut" is a substring of the method leaves' "type: cut_method",
    # which would put all 600-odd leaves in the index as cuts.
    if not re.search(r"^\s*type:\s*cut\s*$", match.group(1), re.MULTILINE):
        return None
    return match.group(1)


def _meta(block: str) -> Dict[str, Any]:
    meta: Dict[str, Any] = {"methods": []}
    current = ""
    for raw in block.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            if current:
                meta[current].append(line[2:].strip())
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if key == "methods":
            meta["methods"] = []
            current = "methods"
        elif key in {"name", "name_sv", "name_da", "slug", "category"}:
            meta[key] = value
            current = ""
        else:
            current = ""
    return meta


def _section_paragraph(text: str, heading: str, paragraphs: int = 2) -> str:
    """The technique and the target of a leaf: its first two paragraphs.

    A method leaf states the technique in its first paragraph and the internal
    target and total time in its second ("Target internal: 95–100 °C ... Total
    oven time: 45–60 minutes"). One alone is half the statement.
    """
    match = re.search(rf"^## {re.escape(heading)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        return ""
    found = []
    for block in match.group(1).split("\n\n"):
        cleaned = " ".join(block.split())
        if cleaned and not cleaned.startswith("#"):
            found.append(cleaned)
        if len(found) >= paragraphs:
            break
    return " ".join(found)


def cut_index() -> List[Dict[str, Any]]:
    """Every cut file, with the names and methods its own frontmatter states."""
    global _index
    if _index is not None:
        return _index
    cuts: List[Dict[str, Any]] = []
    if RECIPES_DIR.is_dir():
        for path in sorted(RECIPES_DIR.rglob("*.md")):
            try:
                with path.open(encoding="utf-8") as handle:
                    head = handle.read(4096)
            except OSError:
                continue
            block = _cut_block(head)
            if not block:
                continue
            meta = _meta(block)
            slug = str(meta.get("slug") or "").strip()
            if not slug:
                continue
            cuts.append(
                {
                    "slug": slug,
                    "name": str(meta.get("name") or slug).strip(),
                    "name_sv": str(meta.get("name_sv") or "").strip(),
                    "name_da": str(meta.get("name_da") or "").strip(),
                    "methods": [str(m) for m in meta.get("methods") or []],
                    "path": path,
                }
            )
    _index = cuts
    return cuts


def localized_name(cut: Dict[str, Any], language: str) -> str:
    if language == "sv" and cut.get("name_sv"):
        return cut["name_sv"]
    if language == "da" and cut.get("name_da"):
        return cut["name_da"]
    return cut.get("name") or cut["slug"]


def _method_leaf(slug: str, method: str) -> Optional[Path]:
    path = RECIPES_DIR.rglob(f"{slug}-{method}.md")
    return next(iter(path), None)


def technique(slug: str, method: str) -> str:
    """The method leaf's own technique paragraph for this cut × method."""
    key = (slug, method)
    if key in _technique_cache:
        return _technique_cache[key]
    text = ""
    path = _method_leaf(slug, method)
    if path is not None:
        try:
            body = path.read_text(encoding="utf-8")
        except OSError:
            body = ""
        text = _section_paragraph(body, "Cut profile")
        if any(marker in text.lower() for marker in STUB_MARKERS):
            text = ""
        text = _truncate_sentences(text, MAX_TECHNIQUE_CHARS)
    _technique_cache[key] = text
    return text


def _truncate_sentences(text: str, limit: int) -> str:
    """Cut at a sentence, never mid-word.

    A 480-character window once ended the sentence at "a low oven (100–16", which
    is the one number the model then had to guess. A method's technique is read as
    whole statements or it is worse than absent.
    """
    if len(text) <= limit:
        return text
    window = text[:limit]
    end = max(window.rfind(". "), window.rfind("; "))
    if end > limit * 0.5:
        return window[: end + 1].strip()
    end = window.rfind(" ")
    return (window[:end] if end > 0 else window).rstrip(" ,;:–-") + "…"


def method_facts(slug: str, method: str) -> Dict[str, Any]:
    """The rest band and carryover the method leaf's own frontmatter states."""
    key = (slug, method)
    if key in _facts_cache:
        return _facts_cache[key]
    facts: Dict[str, Any] = {}
    path = _method_leaf(slug, method)
    if path is not None:
        try:
            head = path.read_text(encoding="utf-8")[:2000]
        except OSError:
            head = ""
        low = re.search(r"rest_time_min:\s*(\d+)", head)
        high = re.search(r"rest_time_max:\s*(\d+)", head)
        carry = re.search(r"carryover_temp_c:\s*(\d+)", head)
        if low:
            facts["rest"] = (
                int(low.group(1)),
                int(high.group(1)) if high else int(low.group(1)),
            )
        if carry:
            facts["carryover"] = int(carry.group(1))
    _facts_cache[key] = facts
    return facts


def _labels_of(cut: Dict[str, Any]) -> List[str]:
    return [
        _normalize(cut.get("name")),
        _normalize(cut.get("name_sv")),
        _normalize(cut.get("name_da")),
    ]


def cuts_for_labels(labels: Iterable[Any]) -> List[Dict[str, Any]]:
    """The cuts the cook named, resolved through the catalogue's own names.

    An exact name wins outright; otherwise a label that is a whole word inside a
    cut's name resolves to that cut ("Potatis" inside "Rostad potatis"). This is
    the same rule the panel uses, so the server and the panel agree on what the
    cook meant.
    """
    index = cut_index()
    found: List[Dict[str, Any]] = []
    seen: set = set()

    def add(cut: Dict[str, Any]) -> None:
        if cut["slug"] not in seen:
            seen.add(cut["slug"])
            found.append(cut)

    for label in labels or []:
        wanted = _normalize(label)
        if not wanted:
            continue
        exact = [cut for cut in index if wanted in _labels_of(cut)]
        if exact:
            add(exact[0])
            continue
        contained = [
            cut
            for cut in index
            if any(
                re.search(rf"\b{re.escape(wanted)}\b", name)
                for name in _labels_of(cut)
                if name
            )
        ]
        if contained:
            contained.sort(key=lambda cut: min(len(name) for name in _labels_of(cut) if name))
            for cut in contained[:2]:
                add(cut)
        if len(found) >= MAX_CUTS:
            break
    return found[:MAX_CUTS]


def catalogue_cuts(
    labels: Iterable[Any],
    cut_context: Optional[Dict[str, Any]],
    language: str = "en",
) -> List[Dict[str, Any]]:
    """The slices the prompts carry: the selected cut first, then the named ones."""
    slices: List[Dict[str, Any]] = []
    seen: set = set()
    index = {cut["slug"]: cut for cut in cut_index()}
    if isinstance(cut_context, dict) and cut_context.get("slug"):
        cut = index.get(str(cut_context["slug"]))
        if cut:
            seen.add(cut["slug"])
            slices.append(cut)
    for cut in cuts_for_labels(labels):
        if cut["slug"] in seen:
            continue
        seen.add(cut["slug"])
        slices.append(cut)
        if len(slices) >= MAX_CUTS:
            break
    result = []
    for cut in slices[:MAX_CUTS]:
        methods = [method for method in cut["methods"] if method in METHOD_MODE_FAMILIES]
        # A dish that promises a crust needs the dry methods first: they are the
        # ones that can keep the promise, and the prompt has room for two.
        methods.sort(key=lambda method: method not in DRY_METHODS)
        techniques: List[Tuple[str, str]] = []
        for method in methods:
            text = technique(cut["slug"], method)
            if not text:
                continue
            techniques.append((method, text))
            if len(techniques) >= MAX_METHODS_PER_CUT:
                break
        result.append(
            {
                "slug": cut["slug"],
                "label": localized_name(cut, language),
                "names": [name for name in _labels_of(cut) if name],
                "methods": cut["methods"],
                "techniques": techniques,
                "facts": {
                    method: method_facts(cut["slug"], method)
                    for method, _ in techniques
                },
            }
        )
    return result


def dry_mode_families(cut: Dict[str, Any]) -> set:
    """The modes this cut's own dry methods are run in."""
    families: set = set()
    for method in cut.get("methods") or []:
        if method not in DRY_METHODS:
            continue
        families.update(METHOD_MODE_FAMILIES.get(method, ()))
    return families


def technique_directive(slices: Optional[List[Dict[str, Any]]]) -> str:
    """The prompt block that gives every named cut its own technique, or ""."""
    if not slices:
        return ""
    lines = [
        "\nCATALOGUE TECHNIQUE (from the cut files in this kitchen's own catalogue —",
        "this is the yardstick each component is cooked by, not a suggestion):",
    ]
    for cut in slices:
        header = f"- {cut['label']} ({cut['slug']}) — published methods: "
        header += ", ".join(cut["methods"]) if cut["methods"] else "none recorded"
        lines.append(header + ".")
        for method, text in cut.get("techniques") or []:
            if not text:
                continue
            facts = (cut.get("facts") or {}).get(method) or {}
            suffix = ""
            if facts.get("rest"):
                low, high = facts["rest"]
                suffix = f" [rest {low} min]" if low == high else f" [rest {low}–{high} min]"
                if facts.get("carryover"):
                    suffix = suffix[:-1] + f"; carryover {facts['carryover']} °C]"
            lines.append(f"  {method}: {text}{suffix}")
    lines.append(
        "Cook each component by the technique its own cut publishes, in a mode the "
        "kitchen has. Do not give a component a method its cut file does not list, "
        "and do not promise a surface — roasted, crisp, grilled — that the method "
        "you chose cannot produce. Rest the meat for the minutes the method publishes, "
        "never less: the centre keeps climbing after it leaves the heat."
    )
    block = "\n".join(lines)
    if len(block) > MAX_DIRECTIVE_CHARS:
        block = block[: MAX_DIRECTIVE_CHARS - 1].rstrip() + "…"
    return block


# How many words may sit between the surface verb and the cut it belongs to:
# "rostad potatis", "ugnsrostad älgstek", "crispy roast potatoes".
SURFACE_WORDS_BEFORE = 2


def _promises_surface(text: str, label: str) -> bool:
    """True when the claim promises a surface for this cut, and only this cut.

    "Rostad potatis" carries its own verb; a description rarely repeats the cut
    name, so the verb may sit a word or two away. The window counts words, not
    characters: a character window reached across "…rostad potatis En smakrik
    älgstek…" and accused the braised roast of promising a crust too.
    """
    if SURFACE_RE.search(label):
        return label in text
    pattern = (
        rf"(?:{SURFACE_STEMS})(?:\s+\w+){{0,{SURFACE_WORDS_BEFORE}}}\s+{re.escape(label)}"
    )
    return bool(re.search(pattern, text))


def surface_problems(
    claim: str,
    slices: Optional[List[Dict[str, Any]]],
    phases: Optional[List[Any]],
    appliance_info: Optional[Dict[str, Any]] = None,
) -> List[str]:
    """A promised roasted/crisp surface needs a phase in a mode that can make one.

    The claim is the dish's own name and description. The promise is recognised
    from the catalogue's own naming ("Rostad potatis", "Roasted Potatoes"), so it
    is the cut file that says what was promised. Nothing is reported when the
    kitchen has no mode for that cut's dry methods at all: then the recipe cannot
    be repaired into keeping the promise, and asking again would be theatre.
    """
    if not slices or not claim:
        return []
    text = _normalize(claim)
    used = {
        str(
            phase.get("mode") if isinstance(phase, dict) else getattr(phase, "mode", "")
        )
        or ""
        for phase in phases or []
    }
    available: set = set()
    for appliance in (appliance_info or {}).get("appliances") or []:
        available.update(str(mode) for mode in (appliance.get("features") or []))
    problems: List[str] = []
    for cut in slices:
        label = _normalize(cut.get("label"))
        if not label:
            continue
        if not _promises_surface(text, label):
            continue
        families = dry_mode_families(cut)
        if not families:
            continue
        runnable = families & available if available else families
        if not runnable:
            continue
        if used & families:
            continue
        problems.append(
            f"The dish promises {cut['label']}, which needs a dry surface, but no "
            "phase uses a mode that can produce one. Its cut file publishes "
            + ", ".join(cut.get("methods") or [])
            + ", which this kitchen runs in: "
            + ", ".join(sorted(runnable))
            + "."
        )
    return problems
