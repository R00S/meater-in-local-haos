"""C1: the cuisine's description and signature rows reach the prompt."""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
MODULE = COMPONENT / "ai_prompt_context.py"
TEMPLATE = COMPONENT / "www" / "panel-class-template.js"
PANEL = COMPONENT / "www" / "kitchen-cooking-panel.js"


def load_module():
    spec = importlib.util.spec_from_file_location("kce_ai_prompt_context", MODULE)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


class CuisineFocusLineTests(unittest.TestCase):
    """The prompt lines the server builds from the panel's slice."""

    @classmethod
    def setUpClass(cls):
        cls.lines = staticmethod(load_module().cuisine_focus_lines)

    def test_description_and_signatures(self):
        lines = self.lines(
            [
                {
                    "id": "swedish",
                    "name": "Swedish",
                    "description": "Husmanskost built on pork, salmon and potato.",
                    "signatures": [
                        {"name": "Gravad lax", "grade": "signature"},
                        {"name": "Köttbullar", "grade": "signature"},
                    ],
                }
            ]
        )
        self.assertEqual(len(lines), 1)
        self.assertIn("Husmanskost", lines[0])
        self.assertIn("Gravad lax (signature)", lines[0])
        self.assertIn("Köttbullar (signature)", lines[0])

    def test_no_slice_no_lines(self):
        self.assertEqual(self.lines(None), [])
        self.assertEqual(self.lines([]), [])
        self.assertEqual(self.lines([{"id": "swedish"}]), [])
        self.assertEqual(self.lines(["not a dict"]), [])

    def test_six_signatures(self):
        signatures = [
            {"name": f"Ingredient {i}", "grade": "signature"} for i in range(9)
        ]
        lines = self.lines(
            [
                {
                    "id": "swedish",
                    "name": "Swedish",
                    "description": "Husmanskost.",
                    "signatures": signatures,
                }
            ]
        )
        self.assertEqual(len(lines), 1)
        self.assertIn("Ingredient 5", lines[0])
        self.assertNotIn("Ingredient 6", lines[0])

    def test_cap_per_cuisine(self):
        lines = self.lines(
            [
                {
                    "id": "swedish",
                    "name": "Swedish",
                    "description": "Husmanskost. " * 80,
                    "signatures": [{"name": "Köttbullar", "grade": "signature"}],
                }
            ]
        )
        self.assertEqual(len(lines), 1)
        self.assertLessEqual(len(lines[0]), 600)
        self.assertTrue(lines[0].endswith("…"))

    def test_skips_entry_without_content(self):
        lines = self.lines([{"id": "empty", "name": "Empty"}])
        self.assertEqual(lines, [])


class CuisineContextPayloadTests(unittest.TestCase):
    """The payload the panel builds from the generated cuisine files."""

    @classmethod
    def setUpClass(cls):
        if shutil.which("node") is None:
            raise unittest.SkipTest("node is required to execute the panel payload")
        template = TEMPLATE.read_text(encoding="utf-8")
        start = template.index("  _buildCuisineContext() {")
        end = template.index("  /**\n   * Phase 6: Generate AI recipes", start)
        cls.method = template[start:end]

        panel = PANEL.read_text(encoding="utf-8")
        data = {
            "descriptions": generated_const(panel, "AI_CUISINE_DESCRIPTIONS"),
            "ingredients": generated_const(panel, "AI_CUISINE_INGREDIENTS"),
            "regions": generated_array(panel, "AI_CUISINE_REGIONS"),
        }
        cls.tmpdir = tempfile.mkdtemp()
        data_path = Path(cls.tmpdir) / "payload-data.json"
        data_path.write_text(json.dumps(data), encoding="utf-8")

        harness = f"""const fs = require('fs');
const D = JSON.parse(fs.readFileSync({json.dumps(str(data_path))}, 'utf8'));
globalThis.AI_CUISINE_DESCRIPTIONS = D.descriptions;
globalThis.AI_CUISINE_INGREDIENTS = D.ingredients;
globalThis.AI_CUISINE_REGIONS = D.regions;
class T {{
{cls.method}
  _localizedField(item, field, fallback) {{
    if (!item) return fallback || '';
    for (const suffix of ['_sv', '_en']) {{
      const v = item[field + suffix];
      if (v !== undefined && v !== null && v !== '') return v;
    }}
    const b = item[field];
    return (b !== undefined && b !== null && b !== '') ? b : (fallback || '');
  }}
}}
const t = new T();
t._cuisineIndex = function() {{
  const regions = (typeof AI_CUISINE_REGIONS !== 'undefined') ? AI_CUISINE_REGIONS : [];
  const byId = {{}};
  for (const region of regions) {{
    for (const cuisine of (region.cuisines || [])) {{
      byId[cuisine.id] = {{ region, cuisine }};
    }}
  }}
  return byId;
}};
t._aiSelectedCuisines = ['swedish'];
const swedish = t._buildCuisineContext();
t._aiSelectedCuisines = [];
const none = t._buildCuisineContext();
t._aiSelectedCuisines = ['swedish', 'japanese'];
const fusion = t._buildCuisineContext();
console.log(JSON.stringify({{ swedish, none, fusion }}));
"""
        script = Path(cls.tmpdir) / "payload.js"
        script.write_text(harness, encoding="utf-8")
        result = subprocess.run(
            ["node", str(script)], capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        cls.payload = json.loads(result.stdout)

    def test_swedish_slice(self):
        swedish = self.payload["swedish"][0]
        self.assertEqual(swedish["id"], "swedish")
        self.assertTrue(swedish["name"])
        self.assertTrue(swedish["description"])
        self.assertGreaterEqual(len(swedish["signatures"]), 1)
        self.assertLessEqual(len(swedish["signatures"]), 6)
        for signature in swedish["signatures"]:
            self.assertEqual(signature["grade"], "signature")
            self.assertTrue(signature["name"])

    def test_no_cuisine_is_null(self):
        self.assertIsNone(self.payload["none"])

    def test_fusion_sends_each_cuisine(self):
        self.assertEqual([c["id"] for c in self.payload["fusion"]], ["swedish", "japanese"])


if __name__ == "__main__":
    unittest.main()
