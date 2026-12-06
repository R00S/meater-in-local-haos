"""The AI suggestion list is pinned to the cut and speaks the user's language.

Two regressions this guards against, both reported from the panel: four generic
dishes came back for a request that named one cut (the cut's slice was only
ever sent with the *detail* request), and a Swedish request listed "Moose Roast"
as the ingredient because the panel sent the English catalogue key instead of
the name the user had clicked.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = COMPONENT / "www" / "panel-class-template.js"
BUILDER = COMPONENT / "ai_recipe_builder.py"
API = COMPONENT / "api.py"


class SuggestionCutContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = TEMPLATE.read_text(encoding="utf-8")
        cls.generate_body = cls._slice(
            "  async _generateAIRecipes() {",
            "      // Call AI recipe generation API",
        )

    @classmethod
    def _slice(cls, start_marker: str, end_marker: str) -> str:
        start = cls.template.index(start_marker)
        end = cls.template.index(end_marker, start)
        return cls.template[start:end]

    def test_suggestion_request_carries_the_cut_slice(self):
        self.assertIn("const cutContext = this._buildCutContext();", self.generate_body)
        self.assertIn("requestBody.cut_context = cutContext;", self.generate_body)

    def test_compulsory_labels_are_the_localized_names(self):
        self.assertIn("aiIngredientLabel", self.generate_body)
        self.assertIn(
            "const compulsoryIngredients = this._selectedIngredients",
            self.generate_body,
        )
        self.assertNotIn(
            ".filter(i => i.compulsory).map(i => i.name);", self.generate_body
        )

    def test_server_passes_the_slice_to_the_suggestion_prompt(self):
        api = API.read_text(encoding="utf-8")
        route = api.index('url = "/api/kitchen_cooking_engine/ai_recipes/generate"')
        self.assertIn(
            'cut_context=data.get("cut_context")', api[route : route + 5000]
        )

        builder = BUILDER.read_text(encoding="utf-8")
        generate = builder[
            builder.index("async def generate_recipe_suggestions") : builder.index(
                "async def get_recipe_detail"
            )
        ]
        self.assertIn("cut_context=normalize_cut_context(cut_context)", generate)

        suggestion_prompt = builder[
            builder.index("def _build_suggestion_prompt") : builder.index(
                "def _build_detail_prompt"
            )
        ]
        self.assertIn(
            "cut_directive = cut_context_directive(cut_context, language)",
            suggestion_prompt,
        )
        self.assertIn(
            "{primary_appliance_directive}{language_directive}{cut_directive}",
            suggestion_prompt,
        )

    def test_a_swedish_request_does_not_echo_the_english_catalogue_key(self):
        if shutil.which("node") is None:
            self.skipTest("node is required to execute the panel methods")

        methods = "\n".join(
            [
                self._slice("  _localizedField(item, field", "  _localizedRegionName(region) {"),
                self._slice(
                    "  _ingDisplayName(ingredient) {",
                    "  /**\n   * Return the translated display name",
                ),
                self._slice(
                    "  _lookupIngDisplayName(name) {",
                    "  /**\n   * Render shelf items as ingredient suggestions",
                ),
            ]
        )
        harness = f"""globalThis.AI_INGREDIENTS = {{
  protein: [{{ id: 'moose_roast', name: 'Moose Roast', cat: 'p',
              name_sv: 'Älgstek', name_da: 'Elgsteg' }}],
}};
class T {{
{methods}
}}
const t = new T();
const out = {{}};
t._language = 'sv';
out.sv = t._lookupIngDisplayName('Moose Roast');
out.custom = t._lookupIngDisplayName('mammas älgstek');
t._language = 'da';
out.da = t._lookupIngDisplayName('moose roast');
t._language = 'en';
out.en = t._lookupIngDisplayName('Moose Roast');
console.log(JSON.stringify(out));
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            script = Path(tmpdir) / "labels.js"
            script.write_text(harness, encoding="utf-8")
            result = subprocess.run(
                ["node", str(script)], capture_output=True, text=True, timeout=60
            )
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        out = json.loads(result.stdout)
        self.assertEqual(out["sv"], "Älgstek")
        self.assertEqual(out["da"], "Elgsteg")
        self.assertEqual(out["en"], "Moose Roast")
        self.assertEqual(out["custom"], "mammas älgstek")


if __name__ == "__main__":
    unittest.main()
