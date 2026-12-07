"""A6 (lite): the panel sends the cut's own slice with an AI recipe request."""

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


def generated_const(panel: str, name: str):
    match = re.search(rf"const {name} = (\{{.*?\}});\n", panel, re.S)
    if not match:
        raise AssertionError(f"{name} not found in the generated panel")
    return json.loads(match.group(1))


class CutPayloadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if shutil.which("node") is None:
            raise unittest.SkipTest("node is required to execute the panel payload")
        template = TEMPLATE.read_text(encoding="utf-8")
        start = template.index("  _buildCutContext() {")
        end = template.index("  /**\n   * Phase 6: Generate AI recipes", start)
        cls.method = template[start:end]

        panel = PANEL.read_text(encoding="utf-8")
        data = {
            "recipes": generated_const(panel, "RECIPE_INDEX"),
            "profiles": generated_const(panel, "CUT_PROFILES_SV"),
        }
        cls.tmpdir = tempfile.mkdtemp()
        data_path = Path(cls.tmpdir) / "cut-data.json"
        data_path.write_text(json.dumps(data), encoding="utf-8")

        harness = f"""const fs = require('fs');
const D = JSON.parse(fs.readFileSync({json.dumps(str(data_path))}, 'utf8'));
globalThis.RECIPE_INDEX = D.recipes;
globalThis.CUT_PROFILES_SV = D.profiles;
globalThis.EXP_TREE = {{}};
class T {{
{cls.method}
  _getSelectedCutData() {{ return this._cut; }}
  _getTargetTempForDoneness(doneness) {{ return this._temps; }}
  _localizedField(item, field, fallback, alt) {{
    return item[field] || alt || fallback || '';
  }}
  _aiEffectiveCutSlug() {{ return this._wizardSlug || null; }}
  _aiCutOptions() {{
    return [{{ slug: 'pork_chop', cut: {{ id: 'pork_chop', slug: 'pork_chop', name: 'Pork Chop' }} }}];
  }}
}}
const t = new T();
t._language = 'sv';
t._selectedDoneness = 'medium';
t._temps = {{ c: 63, f: 145 }};
t._wizardSlug = null;
t._cut = {{ id: 'pork_chop', slug: 'pork_chop', name: 'Pork Chop' }};
const swedish = t._buildCutContext();
t._language = 'en';
const english = t._buildCutContext();
t._cut = null;
t._wizardSlug = 'pork_chop';
const fromWizard = t._buildCutContext();
t._wizardSlug = null;
const none = t._buildCutContext();
console.log(JSON.stringify({{ swedish, english, fromWizard, none }}));
"""
        script = Path(cls.tmpdir) / "cut.js"
        script.write_text(harness, encoding="utf-8")
        result = subprocess.run(
            ["node", str(script)], capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        cls.payload = json.loads(result.stdout)

    def test_slice_carries_the_band_and_methods(self):
        swedish = self.payload["swedish"]
        self.assertEqual(swedish["slug"], "pork_chop")
        self.assertEqual(swedish["name"], "Pork Chop")
        self.assertEqual(swedish["doneness"], "medium")
        self.assertEqual(swedish["target_temp_c"], 63)
        self.assertEqual(swedish["target_temp_f"], 145)
        self.assertIn("pan_fry", swedish["methods"])
        self.assertIn("oven_roast", swedish["methods"])
        self.assertNotIn("overview", swedish["methods"])
        self.assertTrue(swedish["profile_sv"])

    def test_english_output_sends_no_swedish_profile(self):
        self.assertEqual(self.payload["english"]["profile_sv"], "")
        self.assertEqual(self.payload["english"]["slug"], "pork_chop")

    def test_the_wizard_pick_fills_the_same_slice(self):
        from_wizard = self.payload["fromWizard"]
        self.assertEqual(from_wizard["slug"], "pork_chop")
        self.assertEqual(from_wizard["target_temp_c"], 63)
        self.assertIn("oven_roast", from_wizard["methods"])

    def test_no_cut_is_null(self):
        self.assertIsNone(self.payload["none"])


if __name__ == "__main__":
    unittest.main()
