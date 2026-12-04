"""C3: a named dish seeds the suggestion request, as a hint only."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")
BUILDER = (COMPONENT / "ai_recipe_builder.py").read_text(encoding="utf-8")
API = (COMPONENT / "api.py").read_text(encoding="utf-8")


class DishSeedTests(unittest.TestCase):
    def test_prompt_carries_the_seed_as_a_hint(self):
        self.assertIn("DISH SEED: the user wants to cook:", BUILDER)
        self.assertIn("It is a hint, not a rule", BUILDER)
        self.assertIn("{dish_seed_directive}", BUILDER)
        self.assertIn("dish_seed: Optional[str] = None", BUILDER)
        self.assertIn("dish_seed=dish_seed", BUILDER)

    def test_api_passes_it_through(self):
        self.assertIn('dish_seed=data.get("dish_seed")', API)

    def test_panel_offers_the_cuisines_own_dishes(self):
        self.assertIn("_aiDishSeedOptions()", TEMPLATE)
        self.assertIn("AI_CUISINE_INGREDIENTS[cuisineId]", TEMPLATE)
        self.assertIn("requestBody.dish_seed = this._aiDishSeed", TEMPLATE)
        self.assertIn("_renderAIDishSeeds()", TEMPLATE)

    def test_labels_exist_in_all_three_languages(self):
        for lang in ("en", "sv", "da"):
            data = json.loads((COMPONENT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
            self.assertIn("dish_from_cuisine", data["ai_recipe"])


if __name__ == "__main__":
    unittest.main()
