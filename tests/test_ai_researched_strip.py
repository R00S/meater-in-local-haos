"""A3: the cut's own researched recipes are offered before any AI invention."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")


class ResearchedStripTests(unittest.TestCase):
    def test_helper_reads_the_catalogue_indexes(self):
        self.assertIn("_researchedRecipeLeaves()", TEMPLATE)
        self.assertIn("RECIPE_INDEX[slug]", TEMPLATE)
        self.assertIn("RECIPE_TITLES_INDEX[slug]", TEMPLATE)
        # the strip must not call the AI for this
        start = TEMPLATE.index("_researchedRecipeLeaves() {")
        end = TEMPLATE.index("_renderResearchedRecipeStrip() {")
        self.assertNotIn("fetch(", TEMPLATE[start:end])
        self.assertNotIn("ai_recipes", TEMPLATE[start:end])

    def test_strip_opens_the_existing_renderer(self):
        self.assertIn("_renderResearchedRecipeStrip()", TEMPLATE)
        start = TEMPLATE.index("_renderResearchedRecipeStrip() {")
        end = TEMPLATE.index("_renderAIRecipeSuggestions() {")
        self.assertIn("this._openRecipeFile(leaf.url, 0)", TEMPLATE[start:end])
        self.assertIn("_renderResearchedRecipeStrip()", TEMPLATE[end:])

    def test_label_exists_in_all_three_languages(self):
        for lang in ("en", "sv", "da"):
            data = json.loads((COMPONENT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
            self.assertIn("already_researched", data["ai_recipe"])


if __name__ == "__main__":
    unittest.main()
