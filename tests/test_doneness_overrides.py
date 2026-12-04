"""Per-method doneness overrides: leaves inherit the cut's bands and restate only what differs."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = (
    ROOT / "custom_components" / "kitchen_cooking_engine" / "generate_frontend_data.py"
)


def load_generator():
    spec = importlib.util.spec_from_file_location("kce_generate_frontend_data", GENERATOR)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PerMethodDonenessOverrideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gen = load_generator()
        cls.cut_base = {
            "medium_rare": {
                "target_c": 54, "target_f": 129,
                "min_c": 52, "min_f": 126,
                "max_c": 57, "max_f": 135,
                "usda_safe": False,
            },
            "medium": {
                "target_c": 60, "target_f": 140,
                "min_c": 57, "min_f": 135,
                "max_c": 63, "max_f": 145,
                "usda_safe": False,
            },
        }

    def test_leaf_restates_only_what_differs(self):
        merged = self.gen.merge_doneness_targets(
            self.cut_base,
            [{"name": "medium_rare", "target_c": 52, "target_f": 126}],
        )
        # restated values win for this method
        self.assertEqual(merged["medium_rare"]["target_c"], 52)
        self.assertEqual(merged["medium_rare"]["target_f"], 126)
        # everything the leaf omits is inherited from the cut unchanged
        self.assertEqual(merged["medium_rare"]["min_c"], 52)
        self.assertEqual(merged["medium_rare"]["max_c"], 57)
        self.assertEqual(merged["medium_rare"]["usda_safe"], False)
        # other doneness levels are untouched
        self.assertEqual(merged["medium"], self.cut_base["medium"])
        # the base mapping itself is not mutated
        self.assertEqual(self.cut_base["medium_rare"]["target_c"], 54)

    def test_generated_dict_form_is_accepted(self):
        merged = self.gen.merge_doneness_targets(
            self.cut_base, {"medium_rare": {"target_c": 52}}
        )
        self.assertEqual(merged["medium_rare"]["target_c"], 52)
        self.assertEqual(merged["medium_rare"]["target_f"], 129)

    def test_leaf_can_add_a_method_only_level(self):
        merged = self.gen.merge_doneness_targets(
            self.cut_base,
            [{"name": "confit_temp", "target_c": 82, "usda_safe": True}],
        )
        self.assertEqual(merged["confit_temp"]["target_c"], 82)
        self.assertTrue(merged["confit_temp"]["usda_safe"])

    def test_no_overrides_returns_the_cut_bands(self):
        self.assertEqual(self.gen.merge_doneness_targets(self.cut_base, None), self.cut_base)
        self.assertEqual(self.gen.merge_doneness_targets(self.cut_base, []), self.cut_base)


class GeneratedMethodOverrideTests(unittest.TestCase):
    """The two real leaves, end to end through the generated panel."""

    @classmethod
    def setUpClass(cls):
        import json
        import re

        component = ROOT / "custom_components" / "kitchen_cooking_engine"
        panel = (component / "www" / "kitchen-cooking-panel.js").read_text(encoding="utf-8")
        tree = json.loads(
            re.search(r"const EXP_TREE = (\{.*?\});\n", panel, re.S).group(1)
        )
        cls.cuts = {}
        for category in tree.values():
            for meat in category.get("meats", []):
                for cut_type in meat.get("cutTypes", []):
                    for cut in cut_type.get("cuts", []):
                        cls.cuts[cut["id"]] = cut
        cls.recipe_dir = component / "www" / "recipes"

    def leaf_text(self, stem):
        return next(self.recipe_dir.rglob(stem)).read_text(encoding="utf-8")

    def test_tri_tip_oven_roast_overrides_medium_bands(self):
        cut = self.cuts["tri_tip"]
        override = cut["method_overrides"]["oven_roast"]["doneness"]
        self.assertEqual(override["medium_rare"]["target_c"], 50)
        self.assertEqual(override["medium"]["target_c"], 57)
        # the cut's served band is untouched
        self.assertEqual(cut["doneness_targets"]["medium_rare"]["target_c"], 54)
        self.assertEqual(cut["doneness_targets"]["medium"]["target_c"], 60)

    def test_tomahawk_oven_roast_pulls_from_the_oven_at_50(self):
        cut = self.cuts["tomahawk"]
        override = cut["method_overrides"]["oven_roast"]["doneness"]
        self.assertEqual(override["medium_rare"]["target_c"], 50)
        self.assertEqual(cut["doneness_targets"]["medium_rare"]["target_c"], 54)

    def test_every_override_value_appears_in_its_leaf(self):
        """No temperature may be invented: every number is verbatim from the leaf."""
        for cut in self.cuts.values():
            for method, override in (cut.get("method_overrides") or {}).items():
                doneness = override.get("doneness")
                if not doneness:
                    continue
                leaf = self.leaf_text(f"{cut['id']}-{method}.md")
                for level, fields in doneness.items():
                    with self.subTest(cut=cut["id"], method=method, doneness=level):
                        self.assertIn(level.replace("_", "-"), leaf.replace("_", "-"))
                        for value in fields.values():
                            if isinstance(value, bool):
                                continue
                            self.assertIn(str(value), leaf)


if __name__ == "__main__":
    unittest.main()
