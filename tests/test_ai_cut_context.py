"""A1/A5/A7: the cut's own data pins the AI recipe and its probe target."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "custom_components" / "kitchen_cooking_engine" / "ai_cut_context.py"


def load_module():
    spec = importlib.util.spec_from_file_location("kce_ai_cut_context", MODULE)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CutContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = load_module()

    def test_normalize_keeps_the_cut_band(self):
        ctx = self.m.normalize_cut_context(
            {
                "slug": "pork_chop",
                "name": "Pork Chop",
                "doneness": "medium",
                "target_temp_c": "63",
                "methods": ["pan_fry", "grill", "pan_fry"],
                "profile_sv": "Fläskkotlett är  skuren ur karrén.",
            }
        )
        self.assertEqual(ctx["slug"], "pork_chop")
        self.assertEqual(ctx["target_temp_c"], 63)
        self.assertEqual(ctx["target_temp_f"], 145)
        self.assertEqual(ctx["methods"], ["pan_fry", "grill"])
        self.assertEqual(ctx["profile_sv"], "Fläskkotlett är skuren ur karrén.")

    def test_missing_cut_is_none(self):
        self.assertIsNone(self.m.normalize_cut_context(None))
        self.assertIsNone(self.m.normalize_cut_context({}))
        self.assertIsNone(self.m.normalize_cut_context({"slug": "  "}))
        self.assertIsNone(self.m.normalize_cut_context("pork_chop"))

    def test_band_overrides_the_model(self):
        ctx = self.m.normalize_cut_context(
            {"slug": "chuck_roast", "doneness": "pulled", "target_temp_c": 93}
        )
        band = self.m.cut_target_band(ctx)
        self.assertEqual(band["target_temp_c"], 93)
        self.assertEqual(band["target_temp_f"], 199)
        self.assertEqual(band["doneness"], "pulled")
        self.assertIsNone(self.m.cut_target_band(None))

    def test_unknown_method_is_dropped(self):
        ctx = self.m.normalize_cut_context(
            {"slug": "pork_chop", "methods": ["pan_fry", "grill"]}
        )
        self.assertEqual(self.m.allowed_method(ctx, "pan_fry"), "pan_fry")
        self.assertIsNone(self.m.allowed_method(ctx, "probe_only"))
        self.assertIsNone(self.m.allowed_method(ctx, None))
        self.assertEqual(self.m.allowed_method(None, "probe_only"), "probe_only")

    def test_profile_only_in_swedish_and_capped(self):
        ctx = self.m.normalize_cut_context(
            {"slug": "pork_chop", "profile_sv": "Karré. " * 200}
        )
        self.assertEqual(self.m.swedish_cut_profile(ctx, "en"), "")
        profile = self.m.swedish_cut_profile(ctx, "sv")
        self.assertLessEqual(len(profile), 600)
        self.assertTrue(profile.endswith("…"))

    def test_directive_names_cut_band_and_methods(self):
        ctx = self.m.normalize_cut_context(
            {
                "slug": "pork_chop",
                "name": "Pork Chop",
                "doneness": "medium",
                "target_temp_c": 63,
                "methods": ["pan_fry", "grill"],
                "profile_sv": "Fläskkotlett.",
            }
        )
        text = self.m.cut_context_directive(ctx, "sv")
        self.assertIn("Pork Chop", text)
        self.assertIn("63 °C (145 °F)", text)
        self.assertIn("pan_fry", text)
        self.assertIn("Fläskkotlett.", text)
        self.assertIn("do NOT quote it as a block", text)

        english = self.m.cut_context_directive(ctx, "en")
        self.assertNotIn("Fläskkotlett.", english)
        self.assertEqual(self.m.cut_context_directive(None, "sv"), "")


class ParserSignatureTests(unittest.TestCase):
    """The parser must accept the cut slice its call site passes."""

    def test_call_site_and_signature_agree(self):
        builder = (
            ROOT / "custom_components" / "kitchen_cooking_engine" / "ai_recipe_builder.py"
        ).read_text(encoding="utf-8")
        self.assertIn(
            'cut_context: Optional[Dict[str, Any]] = None,\n    ) -> AIRecipeDetail:',
            builder,
        )
        # The call site moved inside the answer validator (an unusable answer now
        # sends the request to the backup agent), so the check is on the arguments
        # it passes, not on the indentation of the day.
        self.assertIn(
            "response, suggestion, normalize_cut_context(cut_context)", builder
        )
        self.assertIn(
            "text, suggestion, normalize_cut_context(cut_context)", builder
        )


class CookWithMeaterTests(unittest.TestCase):
    """A4: a recipe with a cut cooks on the probe at the cut's band."""

    def test_panel_cooks_with_the_cut(self):
        panel = (
            ROOT / "custom_components" / "kitchen_cooking_engine"
            / "www" / "panel-class-template.js"
        ).read_text(encoding="utf-8")
        self.assertIn("recipe.cut_slug && recipe.doneness && recipe.cooking_method", panel)
        self.assertIn("cut_id: recipe.cut_slug,", panel)
        self.assertIn("doneness: recipe.doneness,", panel)
        self.assertIn("cooking_method: recipe.cooking_method,", panel)
        # without a cut the old simple probe cook is still the fallback
        self.assertIn("start_simple_probe_cook", panel)


if __name__ == "__main__":
    unittest.main()
