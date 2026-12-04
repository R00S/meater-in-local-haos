"""B5: a cuisine's fixed-date occasions, windowed in metadata."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
META = json.loads((COMPONENT / "catalog_metadata.json").read_text(encoding="utf-8"))
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")


class OccasionTests(unittest.TestCase):
    def test_windows_are_fixed_dates(self):
        occasions = META["occasions"]
        self.assertIn("midsummer", occasions)
        for name, window in occasions.items():
            for edge in ("start", "end"):
                self.assertTrue(1 <= window[edge]["month"] <= 12, name)
                self.assertTrue(1 <= window[edge]["day"] <= 31, name)
            start = window["start"]["month"] * 100 + window["start"]["day"]
            end = window["end"]["month"] * 100 + window["end"]["day"]
            self.assertLessEqual(start, end, name)
            self.assertTrue(window.get("name"), name)
            self.assertTrue(window.get("sv"), name)
            self.assertTrue(window.get("da"), name)

    def test_midsummer_covers_24_june(self):
        window = META["occasions"]["midsummer"]
        start = window["start"]["month"] * 100 + window["start"]["day"]
        end = window["end"]["month"] * 100 + window["end"]["day"]
        self.assertLessEqual(start, 624)
        self.assertGreaterEqual(end, 624)

    def test_cuisines_name_their_occasions(self):
        swedish = (COMPONENT / "www" / "cuisines" / "swedish.md").read_text(encoding="utf-8")
        front = swedish.split("\n---")[0]
        self.assertIn("occasions:", front)
        self.assertIn("midsummer", front)

    def test_generator_emits_both_constants(self):
        source = (COMPONENT / "generate_frontend_data.py").read_text(encoding="utf-8")
        self.assertIn("def build_cuisine_occasions(", source)
        self.assertIn("const AI_CUISINE_OCCASIONS", source)
        self.assertIn("const OCCASION_WINDOWS", source)

    def test_panel_only_shows_inside_the_window(self):
        self.assertIn("_activeOccasionsForCuisines(", TEMPLATE)
        self.assertIn("if (today < start || today > end) continue;", TEMPLATE)
        self.assertIn("meater.occasion_today", TEMPLATE)


if __name__ == "__main__":
    unittest.main()
