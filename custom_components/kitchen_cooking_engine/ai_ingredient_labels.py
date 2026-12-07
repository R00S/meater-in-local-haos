"""The cook's own ingredient labels, sent with an AI recipe request.

The cook picks a chip and reads one word; the model used to be told that
"ingredient names are translated", so a Swedish pick came back as "Allspice" in
the suggestion's main ingredients and then drifted to "allkrydda" when the detail
prompt translated that English word back. The label is not a translation — it is
the ingredient the cook owns — so both prompts carry it as a locked label and the
detail's answer is checked against it.

Last Updated: 07 Dec 2026, 07:10 CET
Last Change: v0.10.8.12 - the cook's ingredient labels are locked, never translated
"""

from __future__ import annotations

from typing import Any, Iterable, List, Optional

MAX_LABELS = 40
MAX_LABEL_CHARS = 60

LANGUAGE_NAMES = {"en": "English", "sv": "Swedish", "da": "Danish"}


def _key(value: Any) -> str:
    """Compare labels the way a reader would: case and spacing do not matter."""
    return " ".join(str(value or "").split()).lower()


def locked_labels(ingredients: Optional[Iterable[Any]]) -> List[str]:
    """The cook's labels, cleaned, deduplicated and capped.

    Each entry is what the cook read on the chip, already in the recipe language.
    An empty list means the request carried no usable label, and the prompts then
    say nothing at all.
    """
    labels: List[str] = []
    seen = set()
    for ingredient in ingredients or []:
        label = " ".join(str(ingredient or "").split())
        if not label:
            continue
        label = label[:MAX_LABEL_CHARS].strip()
        key = _key(label)
        if key in seen:
            continue
        seen.add(key)
        labels.append(label)
        if len(labels) >= MAX_LABELS:
            break
    return labels


def ingredient_label_directive(
    ingredients: Optional[Iterable[Any]], language: str
) -> str:
    """The prompt block that keeps the cook's own words in the recipe, or ""."""
    labels = locked_labels(ingredients)
    if not labels:
        return ""
    language_name = LANGUAGE_NAMES.get(language, "English")
    return (
        "\nCRITICAL RULE — THE COOK'S OWN INGREDIENT NAMES:\n"
        "These are the labels the cook selected, already written in "
        f"{language_name}: {', '.join(labels)}.\n"
        "Write every one of them exactly as listed — in the dish name, the "
        "description, the ingredient list, the instructions and "
        "step_ingredients. Do NOT translate them into another language, do not "
        "paraphrase them, and do not swap in a near-synonym: never replace one "
        "spice or herb with another, and never replace a single spice with a "
        "spice blend. Every one of them has a job in the dish: if one does not fit "
        "the dish you have in mind, choose a dish in which it does, rather than "
        "bolting it on at the end. An "
        f"ingredient you add yourself is named in {language_name}."
    )


def restore_labels(entries: Optional[Iterable[Any]], labels: Optional[Iterable[Any]]) -> List[str]:
    """Rewrite whole entries that are a locked label back to the cook's spelling.

    Only a whole entry is rewritten ("allspice" -> "Allspice" when that is the
    cook's label). A measured line such as "2 tsp allspice" is left alone: the
    label inside it is the model's own wording and guessing at a swap there would
    be inventing an ingredient, which this module refuses to do.
    """
    index = {_key(label): str(label) for label in labels or []}
    restored: List[str] = []
    for entry in entries or []:
        text = str(entry)
        restored.append(index.get(_key(text), text))
    return restored


def absent_labels(
    entries: Optional[Iterable[Any]], labels: Optional[Iterable[Any]]
) -> List[str]:
    """The cook's labels that no ingredient line mentions at all.

    A label counts as used when it appears inside an ingredient line, so
    "2 tsk kryddpeppar, malen" uses "Kryddpeppar" while an ingredient list that
    answers with "Allkrydda" does not.
    """
    haystack = " | ".join(_key(entry) for entry in entries or [])
    if not haystack:
        return locked_labels(labels)
    return [
        str(label)
        for label in labels or []
        if _key(label) and _key(label) not in haystack
    ]
