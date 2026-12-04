#!/usr/bin/env python3
"""Integrity gate for the Swedish cut profiles (`## Styckesprofil`).

The Swedish profile is the text the Home Assistant panel shows a Swedish user for a
cut or a cut x method. It is written from the Swedish cut's identity, not translated
from the English profile, so it has to pass mechanical checks that no reviewer can
eyeball across 600+ files:

  1. every cut file has a non-empty `name_sv` and a non-empty `## Styckesprofil`;
  2. the Swedish body actually names the cut as `name_sv` names it (the bug this
     exists for: `sirloin_roast.md`, `name_sv: Ryggbiffsstek`, whose text opened
     "Entrecôtestek ...");
  3. the body opens in Swedish, not with the English cut name;
  4. every temperature in the body is already stated somewhere else in the same
     file, so no invented degree can enter the Swedish text;
  5. no known machine-translation or Norwegian/Danish leftovers;
  6. no USDA safety temperature (63/71/74 °C) presented as the Swedish rule —
     Livsmedelsverket gives 70 °C for köttfärs and treats the interior of whole
     muscle as a sensory choice;
  7. `name_sv` is unique inside a category's `cut_type` (no two buttons with the
     same label);
  8. no method leaf repeats another leaf's Swedish body verbatim (the research ToR
     forbids a copied sibling profile).

Usage:
    python3 scripts/check_swedish_profiles.py [category ...]

Exit status is 1 when any ERROR is found, 0 otherwise. Warnings never fail the run.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECIPE_DIR = ROOT / "custom_components" / "kitchen_cooking_engine" / "www" / "recipes"

SECTION_RE = re.compile(r"^## Styckesprofil[ \t]*\n+(.*?)(?=\n[ \t]*##[ \t]|\Z)", re.S | re.M)
TAG_RE = re.compile(r"<!--\s*KCE:(CUT|CUT_METHOD)\b(.*?)-->", re.S)
# Captures both ends of a range: "79–82 °C" yields 79 and 82.
TEMP_RE = re.compile(
    r"(\d+(?:[.,]\d+)?)\s*(?:[–-]\s*(\d+(?:[.,]\d+)?)\s*)?°\s*C"
)


def temps(pattern: re.Pattern[str], text: str) -> list[str]:
    values: list[str] = []
    for match in pattern.finditer(text):
        for group in match.groups():
            if group:
                values.append(group.replace(",", "."))
    return values

# Words that only appear when a Swedish text is a translation of another language,
# or a leftover from the 2023/2026 bulk translations. Kept narrow on purpose: a
# false positive here costs a reviewer more than a missed defect costs a reader.
FORBIDDEN = {
    "händarbiff": "the cut is Njurtapp",
    "hängarbiff": "the cut is Njurtapp",
    "hängare": "the cut is Njurtapp",
    "benfritt eller benfritt": "'boneless or bone-in' machine output",
    "kollagenosande": "'collagen-dissolving' machine output",
    "löst alignade": "'loosely aligned' machine output",
    "sausageblandningar": "'sausage blends' machine output",
    "ferocious": "English left in the Swedish text",
    "kasusmotion": "'casein motion' machine output",
    "gristle": "English left in the Swedish text",
    "delikate": "Norwegian/Danish left in the Swedish text",
    "trumpinnen": "Norwegian/Danish left in the Swedish text",
    "flæsk": "Danish left in the Swedish text",
    "oksekød": "Danish left in the Swedish text",
    "svinekød": "Danish left in the Swedish text",
    "lammekød": "Danish left in the Swedish text",
    "kylling": "Danish/Norwegian left in the Swedish text",
    "quintessentiell": "'quintessential' machine output",
    "tight ådring": "'tight grain' machine output",
}

ENGLISH_LEFTOVERS = (" the ", " and ", " of the ", " with ", " which ", " from the ")


def parse_frontmatter(block: str) -> dict[str, str]:
    """Collect every value per key, newline-joined.

    The doneness blocks repeat ``target_c``/``min_c``/``max_c`` once per level, so a
    first-wins parser would only ever see the rare level and flag a Swedish text
    quoting the medium-rare figure as an invention.
    """
    collected: dict[str, list[str]] = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        collected.setdefault(key.strip(), []).append(value.strip())
    return {key: "\n".join(values) for key, values in collected.items()}


def strip_markdown(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_`>#]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def key_words(name: str) -> list[str]:
    """Return comparable stems, so 'Rostade rödbetor' matches a body saying 'rödbeta'."""
    plain = unicodedata.normalize("NFC", strip_markdown(name)).lower()
    words = re.findall(r"[a-zåäöéèü0-9\-]+", plain)
    return [word[:5] for word in words if len(word) >= 4]


def check_file(path: Path, cut_files: dict[str, list[dict]]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    rel = path.relative_to(ROOT)
    content = path.read_text(encoding="utf-8")

    tag = TAG_RE.search(content)
    if tag is None:
        return errors, warnings
    kind = tag.group(1)
    front = parse_frontmatter(tag.group(2))

    section = SECTION_RE.search(content)
    if section is None:
        errors.append(f"{rel}: no ## Styckesprofil section")
        return errors, warnings
    body_raw = section.group(1).strip()
    body = strip_markdown(body_raw)
    if not body:
        errors.append(f"{rel}: empty ## Styckesprofil section")
        return errors, warnings

    slug = front.get("slug", path.stem.split("-")[0])
    cut_files.setdefault(slug, []).append(
        {"path": path, "rel": rel, "kind": kind, "front": front, "body": body, "body_raw": body_raw}
    )

    if kind == "CUT":
        name_sv = front.get("name_sv", "").strip()
        if not name_sv:
            errors.append(f"{rel}: no name_sv")
        else:
            words = key_words(name_sv)
            if words and not any(word in body.lower() for word in words):
                errors.append(
                    f"{rel}: the Swedish body never names the cut as name_sv '{name_sv}'"
                )
            name_en = front.get("name", "").strip()
            opening = body.lower()[:120]
            if name_en and name_en.lower() in opening and name_sv.lower() not in opening:
                errors.append(f"{rel}: the Swedish body opens with the English name '{name_en}'")
            if name_en and name_sv.lower() == name_en.lower():
                warnings.append(
                    f"{rel}: name_sv '{name_sv}' is the English trade name — confirm no Swedish name exists"
                )

    lower = body.lower()
    for token, why in FORBIDDEN.items():
        if token in lower:
            errors.append(f"{rel}: leftover '{token}' in the Swedish body ({why})")

    for word in ENGLISH_LEFTOVERS:
        if word in f" {lower} ":
            errors.append(f"{rel}: English phrase '{word.strip()}' left in the Swedish body")
            break

    # Swedish and American safety temperatures are not the same number. USDA's
    # ground-meat 71 °C, poultry 74 °C and whole-cut 63 °C are not Swedish
    # recommendations: Livsmedelsverket gives 70 °C for köttfärs, and for whole
    # muscle — pork and poultry included — the interior temperature is a sensory
    # choice while the surface is what carries the safety argument. A Swedish
    # body may therefore never present a USDA figure as the Swedish rule.
    usda_safety = {
        "71": "USDA 71 °C for ground meat; Livsmedelsverket says 70 °C",
        "74": "USDA 74 °C for poultry; not a Livsmedelsverket figure",
        "63": "USDA 63 °C for whole cuts; not a Livsmedelsverket figure",
    }
    safety_words = ("säker", "genomstekt", "livsmedelsverket", "rekommend", "tillräckligt varm")
    for sentence in re.split(r"(?<=[.!?])\s+", body_raw):
        if not any(word in sentence.lower() for word in safety_words):
            continue
        for value in temps(TEMP_RE, sentence):
            note = usda_safety.get(value)
            if note:
                snippet = re.sub(r"\s+", " ", sentence.strip())[:70]
                errors.append(
                    f"{rel}: {value} °C given as the Swedish safety figure in "
                    f"\"{snippet}…\" ({note})"
                )

    # Every degree stated in Swedish must already exist elsewhere in the file:
    # in the frontmatter (``target_c``, ``usda_safe_c``, ``carryover_temp_c`` …),
    # in the English profile, or in the research tables.
    elsewhere = content.replace(body_raw, " ")
    known = set(temps(TEMP_RE, elsewhere))
    for line in tag.group(2).splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip().endswith("_c"):
            known.add(value.strip().replace(",", "."))
    for value in temps(TEMP_RE, body_raw):
        if value.replace(",", ".") not in known:
            errors.append(
                f"{rel}: temperature {value} °C in the Swedish body is not stated anywhere "
                "else in the file"
            )

    return errors, warnings


def check_duplicates(cut_files: dict[str, list[dict]]) -> list[str]:
    errors: list[str] = []

    # name_sv must be unique inside a cut_type.
    seen: dict[tuple[str, str], Path] = {}
    for entries in cut_files.values():
        for entry in entries:
            if entry["kind"] != "CUT":
                continue
            name_sv = entry["front"].get("name_sv", "").strip()
            cut_type = entry["front"].get("cut_type", "").strip()
            if not name_sv or not cut_type:
                continue
            key = (cut_type, name_sv.lower())
            if key in seen:
                errors.append(
                    f"{entry['rel']}: name_sv '{name_sv}' duplicates "
                    f"{seen[key].relative_to(ROOT)} in cut_type '{cut_type}'"
                )
            else:
                seen[key] = entry["path"]

    # A method leaf may not repeat a sibling leaf's Swedish body.
    for slug, entries in cut_files.items():
        seen_bodies: dict[str, str] = {}
        for entry in entries:
            if entry["kind"] != "CUT_METHOD":
                continue
            method = entry["front"].get("method") or entry["path"].stem.split("-", 1)[-1]
            normalised = re.sub(r"[^a-zåäö0-9 ]", "", entry["body"].lower())
            if len(normalised) < 80:
                continue
            if normalised in seen_bodies:
                errors.append(
                    f"{entry['rel']}: Swedish body is a copy of {seen_bodies[normalised]} "
                    f"(cut '{slug}')"
                )
            else:
                seen_bodies[normalised] = entry["rel"]

    return errors


def main(argv: list[str]) -> int:
    categories = argv[1:] or [
        "beef",
        "pork",
        "lamb",
        "poultry",
        "fish",
        "game",
        "vegetables",
    ]
    errors: list[str] = []
    warnings: list[str] = []
    per_category: dict[str, int] = {}

    for category in categories:
        category_dir = RECIPE_DIR / category
        if not category_dir.is_dir():
            errors.append(f"{category}: no such category directory")
            continue
        cut_files: dict[str, list[dict]] = {}
        before = len(errors)
        for path in sorted(category_dir.rglob("*.md")):
            file_errors, file_warnings = check_file(path, cut_files)
            errors.extend(file_errors)
            warnings.extend(file_warnings)
        errors.extend(check_duplicates(cut_files))
        per_category[category] = len(errors) - before

    for line in warnings:
        print(f"WARN  {line}")
    for line in errors:
        print(f"ERROR {line}")

    print()
    for category in categories:
        print(f"{category:12s} {per_category.get(category, 0)} error(s)")
    print(f"{'total':12s} {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
