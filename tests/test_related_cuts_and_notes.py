"""B6 (related cuts from the same cuisines) and C2 (ingredient notes in the prompt)."""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")
BUILDER = (COMPONENT / "ai_recipe_builder.py").read_text(encoding="utf-8")
API = (COMPONENT / "api.py").read_text(encoding="utf-8")

_spec = importlib.util.spec_from_file_location(
    "prompt_context_under_test", COMPONENT / "ai_prompt_context.py"
)
prompt_context = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(prompt_context)


class RelatedCutsTests(unittest.TestCase):
    def test_the_join_reuses_the_cuisine_rows(self):
        self.assertIn("_relatedCutsFromCuisines(cut, cuisineMatches)", TEMPLATE)
        self.assertIn("AI_CUISINE_INGREDIENTS[match.cuisineId]", TEMPLATE)
        self.assertIn("cuisineId: cuisineId,", TEMPLATE)

    def test_each_chip_opens_the_cuts_own_overview(self):
        start = TEMPLATE.index("_relatedCutsFromCuisines(cut, cuisineMatches) {")
        end = TEMPLATE.index("_buildIngredientNotes() {")
        block = TEMPLATE[start:end]
        self.assertIn("const overview = leavesForCut.overview;", block)
        self.assertIn("related.size >= 6", block)
        self.assertIn("this._openRecipeFile(related.url, 0)", TEMPLATE)

    def test_label_exists_in_all_three_languages(self):
        for lang in ("en", "sv", "da"):
            data = json.loads((COMPONENT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
            self.assertIn("related_cuts", data["meater"])


class IngredientNoteTests(unittest.TestCase):
    def test_lines_are_capped_and_empty_input_is_silent(self):
        lines = prompt_context.ingredient_note_lines(
            [{"name": name, "note": "x" * 500} for name in ("Lax", "Dill", "Potatis", "Grädde")]
        )
        self.assertEqual(len(lines), prompt_context.MAX_NOTES)
        for line in lines:
            self.assertLessEqual(len(line), prompt_context.MAX_CHARS_PER_NOTE + 40)
            self.assertLessEqual(len(line.split(": ", 1)[1]), prompt_context.MAX_CHARS_PER_NOTE)
        self.assertEqual(prompt_context.ingredient_note_lines(None), [])
        self.assertEqual(prompt_context.ingredient_note_lines([{"name": "", "note": "x"}]), [])

    def test_builder_and_api_pass_the_notes(self):
        self.assertIn("ingredient_note_lines", BUILDER)
        self.assertIn("{ingredient_notes_directive}", BUILDER)
        self.assertIn("ingredient_notes: Optional[List[Dict[str, Any]]] = None", BUILDER)
        self.assertIn('ingredient_notes=data.get("ingredient_notes")', API)

    def test_panel_reads_the_rows_and_sends_them(self):
        self.assertIn("_buildIngredientNotes() {", TEMPLATE)
        self.assertIn("requestBody.ingredient_notes = ingredientNotes;", TEMPLATE)

    def test_c4_signatures_are_ranked_before_they_are_sent(self):
        start = TEMPLATE.index("_buildCuisineContext() {")
        end = TEMPLATE.index("_buildCutContext() {")
        block = TEMPLATE[start:end]
        self.assertIn("sort((a, b) => (b.rating || 0) - (a.rating || 0))", block)
        self.assertIn(".slice(0, 6)", block)

    def test_e1_gap_stays_visible(self):
        """The generator prints notes_sv coverage on every build, by design."""
        source = (COMPONENT / "generate_frontend_data.py").read_text(encoding="utf-8")
        self.assertIn("Cuisine notes:", source)


if __name__ == "__main__":
    unittest.main()
