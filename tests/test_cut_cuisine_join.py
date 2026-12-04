"""B1: the cut card's cuisine join, executed from the shipped panel code.

The method is extracted from panel-class-template.js and run under node against the
generated constants, so the test exercises the real implementation instead of a copy.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = COMPONENT / "www" / "panel-class-template.js"
PANEL = COMPONENT / "www" / "kitchen-cooking-panel.js"
I18N = COMPONENT / "i18n"


def generated_const(panel: str, name: str):
    match = re.search(rf"const {name} = (\{{.*?\}});\n", panel, re.S)
    if not match:
        raise AssertionError(f"{name} not found in the generated panel")
    return json.loads(match.group(1))


def generated_array(panel: str, name: str):
    match = re.search(rf"const {name} = (\[.*?\]);\n", panel, re.S)
    if not match:
        raise AssertionError(f"{name} not found in the generated panel")
    return json.loads(match.group(1))


class CutCuisineJoinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if shutil.which("node") is None:
            raise unittest.SkipTest("node is required to execute the panel join")
        template = TEMPLATE.read_text(encoding="utf-8")
        start = template.index("  _cuisineIndex() {")
        end = template.index("  /**\n   * Render a cut-profile card.", start)
        cls.methods = template[start:end]
        cls.template = template

        panel = PANEL.read_text(encoding="utf-8")
        cls.data = {
            "ingredients": generated_const(panel, "AI_CUISINE_INGREDIENTS"),
            "regions": generated_array(panel, "AI_CUISINE_REGIONS"),
            "proteinToSubcat": generated_const(panel, "AI_PROTEIN_TO_SUBCAT"),
        }
        cls.tmpdir = tempfile.mkdtemp()
        data_path = Path(cls.tmpdir) / "join-data.json"
        data_path.write_text(json.dumps(cls.data), encoding="utf-8")
        harness = f"""const fs = require('fs');
const D = JSON.parse(fs.readFileSync({json.dumps(str(data_path))}, 'utf8'));
globalThis.AI_CUISINE_INGREDIENTS = D.ingredients;
globalThis.AI_CUISINE_REGIONS = D.regions;
globalThis.AI_PROTEIN_TO_SUBCAT = D.proteinToSubcat;
class T {{
{cls.methods}
  _localizedField(item, field, fallback) {{
    if (!item) return fallback || '';
    const v = item[field + '_en'];
    if (v !== undefined && v !== null && v !== '') return v;
    const b = item[field];
    return (b !== undefined && b !== null && b !== '') ? b : (fallback || '');
  }}
  _locale() {{ return 'en-GB'; }}
  _getCategory() {{ return {{ id: this._catId }}; }}
  _getMeat() {{ return {{ id: this._meatId }}; }}
}}
const t = new T();
t._catId = 'beef';
const ribeye = t._cutCuisineMatches({{ id: 'ribeye_steak', slug: 'ribeye_steak', name: 'Ribeye Steak' }});
const none = t._cutCuisineMatches(null);
t._catId = '';
t._meatId = '';
const unknown = t._cutCuisineMatches({{ id: 'not_a_cut', slug: 'not_a_cut', name: 'Not A Cut' }});
console.log(JSON.stringify({{ ribeye, unknown, none }}));
t._catId = 'fish';
console.log(JSON.stringify(t._cutCuisineMatches({{ id: 'salmon_fillet', slug: 'salmon_fillet', name: 'Salmon Fillet' }})));
t._catId = 'pork';
console.log(JSON.stringify(t._cutCuisineMatches({{ id: 'pork_chop', slug: 'pork_chop', name: 'Pork Chop' }})));
"""
        script = Path(cls.tmpdir) / "join.js"
        script.write_text(harness, encoding="utf-8")
        result = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        lines = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
        cls.ribeye, cls.unknown, cls.none = lines[0]["ribeye"], lines[0]["unknown"], lines[0]["none"]
        cls.salmon, cls.pork = lines[1], lines[2]

    def test_ribeye_lists_cuisines_with_the_strongest_grade(self) -> None:
        self.assertTrue(self.ribeye, "ribeye must match cuisines")
        self.assertLessEqual(len(self.ribeye), 6)
        for match in self.ribeye:
            self.assertIn(match["grade"], {"signature", "bulk"})
            self.assertTrue(match["cuisine"]["id"])
        # the panel shows the cuisine's own name; the icon comes from the region/cuisine
        self.assertTrue(all("icon" in match for match in self.ribeye))

    def test_salmon_and_pork_match_their_cuisines(self) -> None:
        salmon_ids = [m["cuisine"]["id"] for m in self.salmon]
        for expected in ("finnish", "japanese", "norwegian"):
            self.assertIn(expected, salmon_ids)
        pork_ids = [m["cuisine"]["id"] for m in self.pork]
        self.assertIn("danish", pork_ids)

    def test_scores_are_sorted_and_capped(self) -> None:
        for result in (self.ribeye, self.salmon, self.pork):
            scores = [m["score"] for m in result]
            self.assertEqual(scores, sorted(scores, reverse=True))
            self.assertLessEqual(len(result), 6)

    def test_unknown_cut_and_missing_cut_match_nothing(self) -> None:
        self.assertEqual(self.unknown, [])
        self.assertEqual(self.none, [])

    def test_card_and_translations_are_wired(self) -> None:
        self.assertIn("this._cutCuisineMatches(cut)", self.template)
        self.assertIn("meater.common_in_cuisines", self.template)
        for language in ("en", "sv", "da"):
            strings = json.loads((I18N / f"{language}.json").read_text(encoding="utf-8"))
            self.assertTrue(strings["meater"]["common_in_cuisines"])


if __name__ == "__main__":
    unittest.main()
