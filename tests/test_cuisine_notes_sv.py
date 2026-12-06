"""C5/E1: the ten biggest cuisines carry Swedish notes and Danish names."""

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CUISINES = ROOT / "custom_components" / "kitchen_cooking_engine" / "www" / "cuisines"
GENERATOR = (ROOT / "custom_components" / "kitchen_cooking_engine" / "generate_frontend_data.py").read_text(
    encoding="utf-8"
)
TOP = 10
PER_CUISINE = 6
# Tripe has no settled Danish retail name, so its display falls back to English;
# every other row in scope states one.
NO_DANISH_NAME = {"romanian/beef_tripe"}


def read_rows(path):
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    cuisine_id = None
    for line in text[3:end].splitlines():
        if line.startswith("id:"):
            cuisine_id = line.split(":", 1)[1].strip()
    rows = []
    for line in text[end:].splitlines():
        stripped = line.strip()
        if stripped.startswith("- {") and stripped.endswith("}"):
            try:
                row = yaml.safe_load(stripped[2:])
            except yaml.YAMLError:
                continue
            if isinstance(row, dict):
                rows.append(row)
    return cuisine_id, rows


class NotesSvCoverageTests(unittest.TestCase):
    def test_the_ten_biggest_cuisines_have_swedish_notes_on_their_signatures(self):
        parsed = {}
        for path in sorted(CUISINES.glob("*.md")):
            cuisine_id, rows = read_rows(path)
            signatures = [r for r in rows if r.get("grade") == "signature"]
            if cuisine_id and signatures:
                parsed[cuisine_id] = signatures
        ranked = sorted(parsed.items(), key=lambda item: (-len(item[1]), item[0]))[:TOP]
        self.assertEqual(len(ranked), TOP)

        missing = []
        for cuisine_id, signatures in ranked:
            for row in signatures[:PER_CUISINE]:
                if not row.get("notes_sv"):
                    missing.append(f"{cuisine_id}/{row.get('id')}: notes_sv")
                key = f"{cuisine_id}/{row.get('id')}"
                if not row.get("name_da") and key not in NO_DANISH_NAME:
                    missing.append(f"{key}: name_da")
        self.assertEqual(missing, [])

    def test_the_swedish_note_is_not_the_english_one(self):
        identical = []
        for path in sorted(CUISINES.glob("*.md")):
            cuisine_id, rows = read_rows(path)
            for row in rows:
                if row.get("notes_sv") and row.get("notes_sv") == row.get("notes"):
                    identical.append(f"{cuisine_id}/{row.get('id')}")
        self.assertEqual(identical, [])

    def test_danish_names_reach_the_generated_data(self):
        self.assertIn('entry["name_da"] = item["name_da"]', GENERATOR)

    def test_coverage_is_reported_on_every_build(self):
        self.assertIn("Cuisine notes:", GENERATOR)


if __name__ == "__main__":
    unittest.main()
