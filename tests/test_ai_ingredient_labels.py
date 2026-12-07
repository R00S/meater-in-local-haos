"""The cook's own ingredient labels, locked in both prompts.

Reported from the panel: a Swedish pick came back with "Potato" and "Allspice" in
the suggestion's main ingredients, and the detail recipe then wrote "allkrydda"
where the cook had chosen kryddpeppar. The labels are the cook's words, not a
translation, so both prompts carry them locked and the answer is measured.
"""

from __future__ import annotations

import ast
import importlib.util
import re
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
BUILDER = (COMPONENT / "ai_recipe_builder.py").read_text(encoding="utf-8")
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")
SWEDISH_CUISINE = (COMPONENT / "www" / "cuisines" / "swedish.md").read_text(encoding="utf-8")

_SPEC = importlib.util.spec_from_file_location(
    "ai_ingredient_labels", COMPONENT / "ai_ingredient_labels.py"
)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

absent_labels = _MODULE.absent_labels
ingredient_label_directive = _MODULE.ingredient_label_directive
locked_labels = _MODULE.locked_labels
restore_labels = _MODULE.restore_labels


class LockedLabelTests(unittest.TestCase):
    def test_labels_keep_the_cooks_spelling_and_drop_duplicates(self):
        self.assertEqual(
            locked_labels(["Kryddpeppar", "  potatis ", "Kryddpeppar", ""]),
            ["Kryddpeppar", "potatis"],
        )
        self.assertEqual(locked_labels(None), [])
        self.assertEqual(locked_labels([]), [])

    def test_the_directive_forbids_translating_and_swapping(self):
        directive = ingredient_label_directive(["Kryddpeppar", "Potatis"], "sv")
        self.assertIn("Kryddpeppar, Potatis", directive)
        self.assertIn("already written in Swedish", directive)
        self.assertIn("Do NOT translate", directive)
        self.assertIn("never replace a single spice with a spice blend", directive)
        # Nothing to lock means no block at all.
        self.assertEqual(ingredient_label_directive([], "sv"), "")

    def test_the_directive_names_the_recipe_language(self):
        self.assertIn("already written in Danish", ingredient_label_directive(["Ris"], "da"))
        self.assertIn("already written in English", ingredient_label_directive(["Rice"], "en"))


class RestoreLabelTests(unittest.TestCase):
    def test_a_whole_entry_that_is_a_label_gets_the_cooks_spelling(self):
        self.assertEqual(
            restore_labels(["potatis", "2 tsk kryddpeppar", "Salt"], ["Potatis", "Kryddpeppar", "Salt"]),
            ["Potatis", "2 tsk kryddpeppar", "Salt"],
        )

    def test_a_foreign_word_is_not_guessed_into_a_label(self):
        # Guessing "Allspice" -> "Kryddpeppar" would be inventing an ingredient.
        self.assertEqual(restore_labels(["Allspice"], ["Kryddpeppar"]), ["Allspice"])


class AbsentLabelTests(unittest.TestCase):
    def test_a_measured_line_uses_its_label(self):
        self.assertEqual(
            absent_labels(["400 g älgstek", "2 tsk kryddpeppar, malen"], ["Älgstek", "Kryddpeppar"]),
            [],
        )

    def test_the_reported_substitution_is_caught(self):
        self.assertEqual(
            absent_labels(["400 g älgstek", "1 tsk allkrydda", "Salt"], ["Älgstek", "Kryddpeppar"]),
            ["Kryddpeppar"],
        )

    def test_an_empty_ingredient_list_misses_every_label(self):
        self.assertEqual(absent_labels([], ["Kryddpeppar", "Potatis"]), ["Kryddpeppar", "Potatis"])


class WiringTests(unittest.TestCase):
    def test_both_prompts_lock_the_cooks_labels(self):
        self.assertEqual(BUILDER.count("ingredient_label_directive("), 2)
        self.assertIn("ingredient_label_directive(ingredients, language)", BUILDER)
        self.assertIn("ingredient_label_directive(resolved_ingredients, language)", BUILDER)

    def test_main_ingredients_are_no_longer_asked_to_be_translated(self):
        self.assertNotIn(
            "Only human-facing values such as name, description, and ingredient names are translated.",
            BUILDER,
        )
        self.assertIn("never translates them", BUILDER)

    def test_the_suggestion_and_the_detail_send_the_same_labels(self):
        # The detail request used to send the English catalogue key while the
        # suggestion sent the localized name; that is what re-translated the spice.
        self.assertEqual(TEMPLATE.count("user_ingredients: this._aiIngredientLabels(),"), 2)
        self.assertNotIn("user_ingredients: (this._selectedIngredients || []).map", TEMPLATE)
        self.assertIn("const ingredientNames = this._aiIngredientLabels();", TEMPLATE)

    def test_the_answer_is_checked_and_corrected_once(self):
        self.assertIn("absent_labels(detail.ingredients, labels)", BUILDER)
        self.assertIn("repair_directive(problems)", BUILDER)
        self.assertIn("One corrective round, not a loop", BUILDER)


def load_recipe_problems():
    """Compile the builder's problem list on its own (it pulls Home Assistant in)."""
    appliance = importlib.util.spec_from_file_location(
        "kce_appliance_context_for_problems", COMPONENT / "ai_appliance_context.py"
    )
    appliance_module = importlib.util.module_from_spec(appliance)
    appliance.loader.exec_module(appliance_module)
    catalogue_spec = importlib.util.spec_from_file_location(
        "kce_cut_catalogue_for_problems", COMPONENT / "ai_cut_catalogue.py"
    )
    catalogue_module = importlib.util.module_from_spec(catalogue_spec)
    catalogue_spec.loader.exec_module(catalogue_module)

    tree = ast.parse(BUILDER)
    builder_class = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "AIRecipeBuilder"
    )
    method = next(
        node for node in builder_class.body
        if isinstance(node, ast.FunctionDef) and node.name == "_recipe_problems"
    )
    synthetic = ast.Module(
        body=[
            ast.ClassDef(
                name="Problems",
                bases=[],
                keywords=[],
                body=[method],
                decorator_list=[],
            )
        ],
        type_ignores=[],
    )
    ast.fix_missing_locations(synthetic)
    namespace = {
        "phase_problems": appliance_module.phase_problems,
        "machine_prose_problems": appliance_module.machine_prose_problems,
        "surface_problems": catalogue_module.surface_problems,
        "absent_labels": absent_labels,
        "List": list,
        "Dict": dict,
        "Any": object,
        "Optional": types.SimpleNamespace,
    }
    exec(compile(synthetic, str(COMPONENT / "ai_recipe_builder.py"), "exec"), namespace)
    return namespace["Problems"]._recipe_problems


class RecipeProblemTests(unittest.TestCase):
    """The answer is measured against arithmetic the request itself carries."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.problems = staticmethod(load_recipe_problems())

    def _detail(self, minutes, prep, declared):
        phase = types.SimpleNamespace(
            mode="combi_roast",
            appliance_id="ninja",
            duration_minutes=minutes,
        )
        detail = types.SimpleNamespace(
            phases=[phase],
            ingredients=["400 g älgstek", "1 tsk kryddpeppar"],
            instructions=[],
            prep_time_minutes=prep,
            suggestion=types.SimpleNamespace(name="Älgstek", description=""),
        )
        info = {
            "appliances": [
                {"appliance_id": "ninja", "name": "Ninja", "features": ["combi_roast"]}
            ],
            "features": set(),
        }
        return self.problems(detail, info, "ninja", ["Älgstek", "Kryddpeppar"], declared)

    def test_a_total_that_its_own_phases_do_not_add_up_to_is_reported(self):
        # Exposed by the simulation: 180 stated, 60 min phase + 15 prep.
        problems = self._detail(minutes=60, prep=15, declared=180)
        self.assertEqual(len(problems), 1)
        self.assertIn("180 minutes", problems[0])
        self.assertIn("75 minutes", problems[0])

    def test_a_total_within_twenty_minutes_is_accepted(self):
        self.assertEqual(self._detail(minutes=60, prep=15, declared=80), [])


class SwedishCuisineDataTests(unittest.TestCase):
    """The Swedish file must name the cook's spices the way the cook's jar does."""

    def test_allspice_is_kryddpeppar_not_a_spice_blend(self):
        row = next(
            line for line in SWEDISH_CUISINE.splitlines() if "id: sv_allkrydda_sig" in line
        )
        self.assertIn('name_sv: "Kryddpeppar"', row)
        self.assertNotIn('"Allkrydda"', row)
        self.assertNotIn("allkrydda hög", row)

    def test_no_swedish_cuisine_row_calls_allspice_a_blend(self):
        for line in SWEDISH_CUISINE.splitlines():
            if "name: \"Allspice\"" in line:
                self.assertNotIn('name_sv: "Allkrydda"', line)


if __name__ == "__main__":
    unittest.main()
