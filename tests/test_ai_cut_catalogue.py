"""The catalogue as the yardstick: every named cut's technique, and the surface check.

The detail prompt used to carry three probe bullets for the protein and nothing
for the rest, so a dish could promise "rostad potatis" while the model had never
seen the potato's own method file. These tests hold both halves: the technique
reaches the prompt, and a promised crust without a dry phase is a problem.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
BUILDER = (COMPONENT / "ai_recipe_builder.py").read_text(encoding="utf-8")

_SPEC = importlib.util.spec_from_file_location(
    "ai_cut_catalogue", COMPONENT / "ai_cut_catalogue.py"
)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

catalogue_cuts = _MODULE.catalogue_cuts
cut_index = _MODULE.cut_index
cuts_for_labels = _MODULE.cuts_for_labels
dry_mode_families = _MODULE.dry_mode_families
surface_problems = _MODULE.surface_problems
technique_directive = _MODULE.technique_directive


KITCHEN = {
    "appliances": [
        {
            "appliance_id": "crocks",
            "name": "Crockpot",
            "features": ["sear", "pressure_cook", "slow_cook", "simmer"],
        },
        {
            "appliance_id": "ninja",
            "name": "Ninja Combi",
            "features": ["air_fry", "combi_crisp", "combi_roast", "roast", "oven"],
        },
    ],
    "features": set(),
}

POTATO_ONLY_KITCHEN = {
    "appliances": [
        {
            "appliance_id": "crocks",
            "name": "Crockpot",
            "features": ["sear", "pressure_cook", "slow_cook"],
        }
    ],
    "features": set(),
}


def phase(mode, appliance_id="crocks"):
    return {"mode": mode, "appliance_id": appliance_id, "duration_minutes": 30}


class IndexTests(unittest.TestCase):
    def test_only_cut_files_are_cuts(self):
        # "type: cut" is a substring of the method leaves' "type: cut_method";
        # that mistake made every leaf a cut named "Moose Roast × Oven Roast".
        index = cut_index()
        slugs = [cut["slug"] for cut in index]
        self.assertEqual(slugs.count("moose_roast"), 1)
        moose = next(cut for cut in index if cut["slug"] == "moose_roast")
        self.assertEqual(moose["name_sv"], "Älgstek")
        self.assertEqual(
            moose["methods"], ["braise", "oven_roast", "slow_cooker", "smoker"]
        )
        self.assertTrue(all("×" not in cut["name"] for cut in index))

    def test_the_cooks_labels_resolve_to_their_cuts(self):
        slugs = [cut["slug"] for cut in cuts_for_labels(["Älgstek", "Potatis", "Kryddpeppar"])]
        self.assertIn("moose_roast", slugs)
        self.assertIn("roasted_potatoes", slugs)
        self.assertNotIn("sweet_potato", " ".join(slugs))

    def test_an_unknown_label_adds_nothing(self):
        self.assertEqual(cuts_for_labels(["Kryddpeppar"]), [])


class TechniqueTests(unittest.TestCase):
    def test_every_named_cut_carries_its_own_method_technique(self):
        slices = catalogue_cuts(["Älgstek", "Potatis"], {"slug": "moose_roast"}, "sv")
        labels = [cut["label"] for cut in slices]
        self.assertEqual(labels[0], "Älgstek")
        self.assertIn("Rostad potatis", labels)
        potato = next(cut for cut in slices if cut["slug"] == "roasted_potatoes")
        text = " ".join(technique for _, technique in potato["techniques"])
        # The potato's own leaf, not the roast's: parboiling, hot fat, 220 °C.
        self.assertIn("pre-boiling", text)
        self.assertIn("220 °C", text)
        self.assertEqual(potato["techniques"][0][0], "air_fryer")

    def test_a_leaf_without_research_does_not_take_a_slot(self):
        # brisket-smoker is now collected; reindeer_roast has four methods, and
        # the braise leaf now has research, so oven_roast and braise take a slot.
        # The smoker leaf is still a stub and must not take one.
        slices = catalogue_cuts([], {"slug": "reindeer_roast"}, "sv")
        reindeer = slices[0]
        methods = [method for method, _ in reindeer["techniques"]]
        self.assertEqual(methods, ["oven_roast", "braise"])
        for _, text in reindeer["techniques"]:
            self.assertNotIn("Research pending", text)
            self.assertTrue(text)

    def test_the_directive_names_methods_and_forbids_an_unpublished_one(self):
        slices = catalogue_cuts(["Älgstek", "Potatis"], {"slug": "moose_roast"}, "sv")
        directive = technique_directive(slices)
        self.assertIn("CATALOGUE TECHNIQUE", directive)
        self.assertIn("published methods: air_fryer, boil, oven_roast", directive)
        self.assertIn("do not promise a surface", directive)
        self.assertLessEqual(len(directive), _MODULE.MAX_DIRECTIVE_CHARS)

    def test_no_cut_means_no_block(self):
        self.assertEqual(technique_directive([]), "")
        self.assertEqual(technique_directive(None), "")


class SurfaceTests(unittest.TestCase):
    def setUp(self):
        self.slices = catalogue_cuts(["Älgstek", "Potatis"], {"slug": "moose_roast"}, "sv")
        self.claim = "Kryddad Älgstek med rostad potatis"

    def test_a_promised_roast_without_a_dry_phase_is_reported(self):
        problems = surface_problems(
            self.claim,
            self.slices,
            [phase("sear"), phase("pressure_cook"), phase("pressure_cook")],
            KITCHEN,
        )
        self.assertEqual(len(problems), 1)
        self.assertIn("Rostad potatis", problems[0])
        self.assertIn("air_fry", problems[0])

    def test_a_dry_phase_keeps_the_promise(self):
        problems = surface_problems(
            self.claim,
            self.slices,
            [phase("pressure_cook"), phase("air_fry", "ninja")],
            KITCHEN,
        )
        self.assertEqual(problems, [])

    def test_a_kitchen_without_a_dry_mode_is_not_asked_again(self):
        # Nothing can be repaired if no selected appliance can brown anything.
        problems = surface_problems(
            self.claim,
            self.slices,
            [phase("pressure_cook")],
            POTATO_ONLY_KITCHEN,
        )
        self.assertEqual(problems, [])

    def test_the_promise_belongs_to_the_cut_next_to_it(self):
        # From a real simulation answer: the potatoes were promised a roast and
        # the moose was braised. A character window reached across the seam and
        # accused the roast too.
        problems = surface_problems(
            "Kryddad älgstek med rostad potatis En smakrik älgstek som bryns i "
            "crockpotten och tryckkokas med potatisen",
            self.slices,
            [phase("sear"), phase("pressure_cook")],
            KITCHEN,
        )
        self.assertEqual(len(problems), 1)
        self.assertIn("Rostad potatis", problems[0])

    def test_a_promised_roast_on_the_protein_itself_still_counts(self):
        problems = surface_problems(
            "Grillad älgstek med gräddsås",
            self.slices,
            [phase("slow_cook")],
            KITCHEN,
        )
        self.assertEqual(len(problems), 1)
        self.assertIn("Älgstek", problems[0])

    def test_a_dish_that_promises_no_surface_is_left_alone(self):
        problems = surface_problems(
            "Klassisk älgstek med gräddsås",
            self.slices,
            [phase("slow_cook")],
            KITCHEN,
        )
        self.assertEqual(problems, [])

    def test_the_dry_families_come_from_the_cuts_own_methods(self):
        potato = next(cut for cut in self.slices if cut["slug"] == "roasted_potatoes")
        families = dry_mode_families(potato)
        self.assertIn("air_fry", families)
        self.assertIn("oven", families)
        self.assertNotIn("pressure_cook", families)
        moose = next(cut for cut in self.slices if cut["slug"] == "moose_roast")
        self.assertIn("slow_cooker", moose["methods"])
        self.assertNotIn("pressure_cook", dry_mode_families(moose))


class WiringTests(unittest.TestCase):
    def test_both_prompts_carry_the_catalogue_technique(self):
        self.assertEqual(BUILDER.count("technique_directive(named_cuts)"), 2)
        self.assertEqual(BUILDER.count("named_cuts=named_cuts"), 2)

    def test_the_answer_is_checked_for_a_promised_surface(self):
        self.assertIn("surface_problems(", BUILDER)
        self.assertIn("a promised crust needs a dry phase", BUILDER)
        self.assertEqual(BUILDER.count("self._recipe_problems("), 2)


if __name__ == "__main__":
    unittest.main()
