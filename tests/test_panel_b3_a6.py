"""B3 (cuisine order in the cut tree) and A6 (an optional cut in the wizard)."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")


class CuisineSorterTests(unittest.TestCase):
    def test_sorting_is_derived_from_the_cuisine_rows(self):
        self.assertIn("_cuisineScore(cuisineId, cut)", TEMPLATE)
        self.assertIn("AI_CUISINE_INGREDIENTS[cuisineId]", TEMPLATE)
        self.assertIn("_cuisineSortedCuts(cuts)", TEMPLATE)

    def test_without_a_cuisine_the_catalogue_order_is_kept(self):
        start = TEMPLATE.index("_cuisineSortedCuts(cuts) {")
        end = TEMPLATE.index("_renderCuisineSorter() {")
        self.assertIn("if (!cuisineId", TEMPLATE[start:end])
        self.assertIn("return cuts;", TEMPLATE[start:end])

    def test_the_selector_sits_above_the_cut_list(self):
        self.assertIn("this._renderCuisineSorter()", TEMPLATE)
        self.assertIn("this._cuisineSortedCuts(this._getCuts())", TEMPLATE)

    def test_labels_exist_in_all_three_languages(self):
        for lang in ("en", "sv", "da"):
            data = json.loads((COMPONENT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
            self.assertIn("cuisine_filter", data["meater"])


class WizardCutPickerTests(unittest.TestCase):
    def test_every_cut_comes_from_the_catalogue(self):
        self.assertIn("_aiCutOptions() {", TEMPLATE)
        self.assertIn("Object.values(EXP_TREE)", TEMPLATE)

    def test_skipping_the_step_changes_nothing(self):
        start = TEMPLATE.index("_renderAICutPicker() {")
        end = TEMPLATE.index("_buildCutContext() {") if "_buildCutContext() {" in TEMPLATE[start:] else len(TEMPLATE)
        self.assertIn("if (!options.length) return html``;", TEMPLATE[start:end])
        self.assertIn("cut_picker_none", TEMPLATE[start:end])

    def test_the_picked_cut_fills_the_same_slice(self):
        start = TEMPLATE.index("_buildCutContext() {")
        end = TEMPLATE.index("\n  }\n", start)
        block = TEMPLATE[start:end]
        # The wizard's own pick (or the cut the ingredients name) is what fills it.
        self.assertIn("this._aiEffectiveCutSlug()", block)
        self.assertIn("slug: slug,", block)

    def test_labels_exist_in_all_three_languages(self):
        for lang in ("en", "sv", "da"):
            data = json.loads((COMPONENT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
            self.assertIn("cut_picker", data["ai_recipe"])


if __name__ == "__main__":
    unittest.main()
