"""The optional cut step finds the cut the picked ingredients already name.

Reported from the panel: choosing the cut meant hunting in a list of every cut in
the catalogue. The wizard now matches the chips against the names a cut's own file
publishes, which is the same data the picker lists, and the reader can still pick
another cut or say "no cut".
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "custom_components" / "kitchen_cooking_engine" / "www" / "panel-class-template.js"

EXP_TREE = {
    "game": {
        "icon": "🦌",
        "meats": [
            {
                "cutTypes": [
                    {
                        "name": "Roasts",
                        "name_sv": "Stekar",
                        "name_da": "Stege",
                        "cuts": [
                            {
                                "slug": "game/moose/moose_roast",
                                "name": "Moose Roast",
                                "name_sv": "Älgstek",
                                "name_da": "Elgsteg",
                            },
                            {
                                "slug": "game/moose/moose_shoulder",
                                "name": "Moose Shoulder",
                                "name_sv": "Älgbog",
                                "name_da": "Elgbov",
                            },
                        ],
                    }
                ]
            }
        ],
    },
    "pork": {
        "icon": "🐖",
        "meats": [
            {
                "cutTypes": [
                    {
                        "name": "Roasts",
                        "name_sv": "Stekar",
                        "name_da": "Stege",
                        "cuts": [
                            {
                                "slug": "pork/pork_shoulder",
                                "name": "Pork Shoulder",
                                "name_sv": "Fläskstek",
                                "name_da": "Flæskesteg",
                            }
                        ],
                    }
                ]
            }
        ],
    },
}

# Two catalogue rows that share a localized name: the guess must not choose one.
EXP_TREE_TWIN = json.loads(json.dumps(EXP_TREE))
EXP_TREE_TWIN["pork"]["meats"][0]["cutTypes"][0]["cuts"][0]["name_sv"] = "Älgstek"

AI_INGREDIENTS = {
    "protein": [
        {"name": "Moose Roast", "name_sv": "Älgstek", "name_da": "Elgsteg", "cat": "p"},
        {"name": "Potato", "name_sv": "Potatis", "name_da": "Kartoffel", "cat": "v"},
    ]
}


class AutoCutPickTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = TEMPLATE.read_text(encoding="utf-8")

    @classmethod
    def _slice(cls, start_marker: str, end_marker: str) -> str:
        start = cls.template.index(start_marker)
        end = cls.template.index(end_marker, start)
        return cls.template[start:end]

    @classmethod
    def _methods(cls) -> str:
        return "\n".join(
            [
                cls._slice("  _localizedField(item, field", "  _localizedRegionName(region) {"),
                cls._slice(
                    "  _ingDisplayName(ingredient) {",
                    "  /**\n   * Return the translated display name",
                ),
                cls._slice(
                    "  _lookupIngDisplayName(name) {",
                    "  /**\n   * Render shelf items as ingredient suggestions",
                ),
                cls._slice(
                    "  _aiCutOptions() {",
                    "  /**\n   * The cut the selected ingredients already name",
                ),
                cls._slice(
                    "  _aiAutoCutSlug() {",
                    "  /**\n   * A6: optional cut step in the wizard",
                ),
            ]
        )

    def _run(self, tree, language: str, selected, picked=None, dismissed=False):
        if shutil.which("node") is None:
            self.skipTest("node is required to execute the panel methods")
        harness = f"""const EXP_TREE = {json.dumps(tree)};
globalThis.AI_INGREDIENTS = {json.dumps(AI_INGREDIENTS)};
class T {{
{self._methods()}
}}
const t = new T();
t._language = {json.dumps(language)};
t._aiPickedCutSlug = {json.dumps(picked)};
t._aiCutDismissed = {json.dumps(dismissed)};
t._selectedIngredients = {json.dumps(selected)};
console.log(JSON.stringify({{
  auto: t._aiAutoCutSlug(),
  effective: t._aiEffectiveCutSlug(),
}}));
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            script = Path(tmpdir) / "autocut.js"
            script.write_text(harness, encoding="utf-8")
            result = subprocess.run(
                ["node", str(script)], capture_output=True, text=True, timeout=60
            )
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        return json.loads(result.stdout)

    def test_the_ingredient_names_its_cut(self):
        out = self._run(EXP_TREE, "sv", [{"name": "Moose Roast", "compulsory": True}])
        self.assertEqual(out["auto"], "game/moose/moose_roast")
        self.assertEqual(out["effective"], "game/moose/moose_roast")

    def test_the_english_catalogue_key_and_the_localized_label_both_match(self):
        for language in ("sv", "da", "en"):
            with self.subTest(language=language):
                out = self._run(EXP_TREE, language, [{"name": "Moose Roast"}])
                self.assertEqual(out["auto"], "game/moose/moose_roast")

    def test_an_ingredient_that_names_no_cut_matches_none(self):
        out = self._run(EXP_TREE, "sv", [{"name": "Potato"}, {"name": "mammas älgstek"}])
        self.assertIsNone(out["auto"])
        self.assertIsNone(out["effective"])

    def test_two_equally_specific_cuts_are_left_to_the_reader(self):
        # A chip the catalogue does not know reaches the cuts by its own name only,
        # and two cuts that carry that name are a tie: nothing is guessed.
        out = self._run(EXP_TREE_TWIN, "sv", [{"name": "Älgstek"}])
        self.assertIsNone(out["auto"])

        # A row that matches in both its names beats a name-only collision.
        specific = self._run(EXP_TREE_TWIN, "sv", [{"name": "Moose Roast"}])
        self.assertEqual(specific["auto"], "game/moose/moose_roast")

    def test_the_readers_own_pick_wins_and_no_cut_stays_no_cut(self):
        picked = self._run(
            EXP_TREE, "sv", [{"name": "Moose Roast"}], picked="pork/pork_shoulder"
        )
        self.assertEqual(picked["effective"], "pork/pork_shoulder")

        dismissed = self._run(
            EXP_TREE, "sv", [{"name": "Moose Roast"}], dismissed=True
        )
        self.assertIsNone(dismissed["effective"])

    def test_the_wizard_sends_the_cut_it_shows(self):
        self.assertIn("const wizardSlug = this._aiEffectiveCutSlug();", self.template)
        build = self._slice("  _buildCutContext() {", "  /**\n   * Phase 6:")
        self.assertIn("this._aiCutOptions().find(o => o.slug === wizardSlug)", build)
        self.assertNotIn("this._aiPickedCutSlug", build)


if __name__ == "__main__":
    unittest.main()
