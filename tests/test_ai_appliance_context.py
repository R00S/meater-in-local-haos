"""The appliance the cook selected drives the recipe, in all four ways it is picked.

Reported from the panel: a Ninja Combi recipe came back as a plain oven roast that
merely named the appliance. The request carried the appliance id, but the prompt
received a blank name (the registry entry has no brand and no model) and none of
its modes, so the model fell back to a generic oven.
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"

# Loaded by path: the package __init__ pulls Home Assistant in, and this module is
# pure prompt building.
_SPEC = importlib.util.spec_from_file_location(
    "ai_appliance_context", COMPONENT / "ai_appliance_context.py"
)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
sys.modules["ai_appliance_context"] = _MODULE

appliance_display_name = _MODULE.appliance_display_name
compulsory_appliance_rule = _MODULE.compulsory_appliance_rule
cooking_appliances = _MODULE.cooking_appliances
equipment_block = _MODULE.equipment_block
machine_prose_problems = _MODULE.machine_prose_problems
parallel_appliances_rule = _MODULE.parallel_appliances_rule
primary_appliance_rule = _MODULE.primary_appliance_rule
BUILDER = (COMPONENT / "ai_recipe_builder.py").read_text(encoding="utf-8")
API = (COMPONENT / "api.py").read_text(encoding="utf-8")
TEMPLATE = (COMPONENT / "www" / "panel-class-template.js").read_text(encoding="utf-8")


def _mode(mode_id, kind="standard", display=None, description="", span=None, probe=False):
    detail = {
        "type": kind,
        "display_name": display or mode_id,
        "description": description,
        "supports_probe": probe,
    }
    if span:
        detail["temperature_range_c"] = list(span)
    return mode_id, detail


NINJA = {
    "appliance_id": "ninja_combi_ninja_combi",
    "name": "Ninja Combi",
    "brand": "",
    "model": "",
    "features": ["oven", "air_fry", "steam", "slow_cook", "combi_roast", "combi_meal"],
    "feature_details": dict(
        [
            _mode("oven", span=(50, 250), probe=True),
            _mode("air_fry", span=(40, 230)),
            _mode("steam", span=(50, 100)),
            _mode("slow_cook", "modified", span=(85, 95)),
            _mode(
                "combi_roast",
                "special",
                display="Combi Roast",
                description="Steam + Roast combination for juicy roasts",
                span=(120, 220),
                probe=True,
            ),
            _mode(
                "combi_meal",
                "special",
                display="Combi Meal",
                description="Multi-tray complete meal cooking",
                span=(100, 200),
                probe=True,
            ),
        ]
    ),
}

STOVETOP = {
    "appliance_id": "stovetop_hub",
    "name": "Induction hub",
    "brand": "",
    "model": "",
    "features": ["pan_fry"],
    "feature_details": dict([_mode("pan_fry", span=(60, 240))]),
}

CROCKPOT = {
    "appliance_id": "custom_crockpot_turbo_express",
    "name": "Crockpot turbo express",
    "brand": "",
    "model": "",
    "features": ["sear", "slow_cook"],
    "feature_details": dict(
        [_mode("sear", "modified", span=(140, 230)), _mode("slow_cook", "modified", span=(80, 100))]
    ),
}

PROBE = {
    "appliance_id": "meater_probe",
    "name": "MEATER+",
    "brand": "",
    "model": "",
    "features": ["temperature_probe"],
    "feature_details": dict([_mode("temperature_probe")]),
}


def _info(*appliances):
    return {"appliances": list(appliances), "features": set()}


class DisplayNameTests(unittest.TestCase):
    def test_an_entry_without_brand_and_model_is_not_nameless(self):
        self.assertEqual(appliance_display_name(NINJA), "Ninja Combi")
        self.assertEqual(appliance_display_name({"brand": "De'Longhi", "model": "FH1394"}), "De'Longhi FH1394")
        self.assertEqual(appliance_display_name({"brand": "", "model": ""}), "")
        self.assertEqual(appliance_display_name(None), "")


class EquipmentBlockTests(unittest.TestCase):
    def test_no_appliance_means_no_block(self):
        self.assertEqual(equipment_block(None), "")
        self.assertEqual(equipment_block({"appliances": []}), "")

    def test_the_block_carries_the_modes_and_their_ranges(self):
        block = equipment_block(_info(NINJA), "ninja_combi_ninja_combi")
        self.assertIn("Ninja Combi", block)
        self.assertIn("oven (50–250 °C)", block)
        self.assertIn("combi_roast", block)
        self.assertIn("Steam + Roast combination for juicy roasts", block)
        self.assertIn("PRIMARY", block)

    def test_the_other_selected_appliances_cook_and_the_probe_only_monitors(self):
        block = equipment_block(_info(NINJA, STOVETOP, PROBE), "ninja_combi_ninja_combi")
        primary_line = next(line for line in block.splitlines() if "Ninja Combi" in line)
        self.assertIn("PRIMARY", primary_line)
        stove_line = next(line for line in block.splitlines() if "Induction hub" in line)
        self.assertIn("cooks in parallel with the primary", stove_line)
        probe_line = next(line for line in block.splitlines() if "MEATER+" in line)
        self.assertIn("monitoring only", probe_line)
        self.assertIn("overlaps where that saves time", block)

    def test_one_appliance_is_not_told_to_cook_in_parallel(self):
        block = equipment_block(_info(NINJA), "ninja_combi_ninja_combi")
        self.assertNotIn("overlaps", block)
        self.assertNotIn("cooks in parallel", block)

    def test_a_mode_the_entry_does_not_publish_is_never_listed(self):
        block = equipment_block(_info(STOVETOP))
        self.assertIn("pan_fry", block)
        self.assertNotIn("combi_roast", block)


class PrimaryRuleTests(unittest.TestCase):
    def test_the_main_appliance_is_named_and_its_phases_are_demanded(self):
        rule = primary_appliance_rule(_info(NINJA, PROBE), "ninja_combi_ninja_combi")
        self.assertIn("Ninja Combi", rule)
        self.assertIn('"phases" MUST set "mode"', rule)
        self.assertIn("Do NOT write a generic oven recipe", rule)

    def test_no_main_appliance_and_unknown_ids_say_nothing(self):
        self.assertEqual(primary_appliance_rule(_info(NINJA), None), "")
        self.assertEqual(primary_appliance_rule(_info(NINJA), "gone"), "")
        self.assertEqual(primary_appliance_rule(None, "ninja_combi_ninja_combi"), "")

    def test_one_cooking_appliance_is_cooked_in_from_start_to_finish(self):
        rule = primary_appliance_rule(_info(NINJA, PROBE), "ninja_combi_ninja_combi")
        self.assertIn("from start to finish", rule)
        self.assertNotIn("not the only appliance", rule)

    def test_several_cooking_appliances_keep_the_primary_without_demanding_the_rest(self):
        rule = primary_appliance_rule(_info(NINJA, STOVETOP), "ninja_combi_ninja_combi")
        self.assertNotIn("from start to finish", rule)
        self.assertIn("another selected appliance", rule)
        # The simulation's failure: a rule that demanded every appliance is how a
        # cauliflower came with a second, invented side dish.
        self.assertIn("Do not add a component so that an appliance gets used", rule)

    def test_parallel_cooking_is_demanded_only_with_two_cooks(self):
        self.assertEqual(parallel_appliances_rule(_info(NINJA, PROBE)), "")
        self.assertEqual(parallel_appliances_rule(_info(NINJA)), "")
        rule = parallel_appliances_rule(_info(NINJA, STOVETOP, CROCKPOT))
        self.assertIn("PARALLEL COOKING", rule)
        self.assertIn("Ninja Combi, Induction hub, Crockpot", rule)
        self.assertIn('"appliance_id"', rule)
        self.assertIn("square brackets", rule)
        self.assertIn("at the same time", rule)

    def test_the_block_shows_the_id_a_phase_has_to_copy(self):
        block = equipment_block(_info(NINJA, STOVETOP, CROCKPOT), "ninja_combi_ninja_combi")
        self.assertIn("[ninja_combi_ninja_combi]", block)
        self.assertIn("[stovetop_hub]", block)
        self.assertIn("[custom_crockpot_turbo_express]", block)

    def test_the_probe_alone_is_not_a_cooking_appliance(self):
        self.assertEqual([a["name"] for a in cooking_appliances(_info(NINJA, PROBE))], ["Ninja Combi"])
        self.assertEqual(len(cooking_appliances(_info(NINJA, STOVETOP, CROCKPOT))), 3)

    def test_a_starred_appliance_is_compulsory_in_every_recipe(self):
        rule = compulsory_appliance_rule(_info(NINJA), ["ninja_combi_ninja_combi"])
        self.assertIn("EVERY recipe must", rule)
        self.assertIn("Ninja Combi", rule)
        self.assertEqual(compulsory_appliance_rule(_info(NINJA), []), "")
        self.assertEqual(compulsory_appliance_rule(_info(NINJA), ["unknown"]), "")


class WiringTests(unittest.TestCase):
    def test_both_prompts_use_the_block_and_both_rules(self):
        suggestion = BUILDER[
            BUILDER.index("def _build_suggestion_prompt") : BUILDER.index(
                "def _build_detail_prompt"
            )
        ]
        detail = BUILDER[BUILDER.index("def _build_detail_prompt") :]
        for prompt in (suggestion, detail):
            self.assertIn("equipment_block(appliance_info, main_appliance_id)", prompt)
            self.assertIn("primary_appliance_rule(", prompt)
            self.assertIn("parallel_appliances_rule(appliance_info)", prompt)
            self.assertIn("compulsory_appliance_rule(", prompt)

    def test_a_phase_names_the_appliance_that_runs_it(self):
        self.assertIn('"appliance_id": "the id of the appliance that runs this phase"', BUILDER)
        self.assertIn('appliance_id=str(phase_data.get("appliance_id") or "")', BUILDER)
        self.assertIn('"appliance_id": getattr(p, "appliance_id", "")', API)
        # The phase model the parser and the API actually use.
        model = (COMPONENT / "recipes" / "models.py").read_text(encoding="utf-8")
        phase_class = model[model.index("class CookingPhase") : model.index("class UnifiedRecipe")]
        self.assertIn('appliance_id: str = ""', phase_class)

    def test_the_phase_model_accepts_the_appliance_it_runs_on(self):
        # The regression this guards: the field was added to a *different*
        # CookingPhase, the builds passed, and every detail request then failed
        # with "unexpected keyword argument 'appliance_id'" on the live instance.
        spec = importlib.util.spec_from_file_location(
            "kce_recipes_models", COMPONENT / "recipes" / "models.py"
        )
        models = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(models)
        phase = models.CookingPhase(
            mode="combi_roast",
            temperature_c=180,
            temperature_f=356,
            duration_minutes=60,
            description="stek",
            appliance_id="ninja_combi_ninja_combi",
        )
        self.assertEqual(phase.appliance_id, "ninja_combi_ninja_combi")
        default = models.CookingPhase(
            mode="oven", temperature_c=200, temperature_f=392, duration_minutes=10, description="x"
        )
        self.assertEqual(default.appliance_id, "")

    def test_the_slice_carries_the_modes_with_their_ranges(self):
        info = BUILDER[BUILDER.index("async def _get_appliance_info") : BUILDER.index("def _build_suggestion_prompt")]
        self.assertIn('"display_name": getattr(feature, "display_name"', info)
        self.assertIn('detail["temperature_range_c"]', info)
        self.assertIn('entry["display_name"] = appliance_display_name(entry)', info)

    def test_the_api_forwards_the_compulsory_ids_on_both_routes(self):
        self.assertEqual(API.count('compulsory_appliance_ids=data.get("compulsory_appliance_ids")'), 2)

    def test_no_appliance_is_injected_into_the_food_list(self):
        # The old "use X programs" ingredient is gone: it was read as a
        # foreign-language food item and forced every component into one appliance.
        self.assertNotIn("primary_appliance_ingredient", BUILDER)
        self.assertNotIn("cooking programs\"", BUILDER)
        self.assertNotIn("use ${applianceName} programs", TEMPLATE)
        self.assertNotIn("programs`.toLowerCase()", TEMPLATE)

    def test_the_ticked_appliances_are_the_ones_sent(self):
        # The checkboxes looked ticked while the request carried only the main
        # appliance; now the state and the tick are the same thing.
        self.assertIn("_seedSecondaryAppliances(mainId) {", TEMPLATE)
        self.assertEqual(TEMPLATE.count("this._seedSecondaryAppliances("), 3)
        self.assertIn(
            "?checked=${(this._selectedSecondaryAppliances || []).includes(a.id)}",
            TEMPLATE,
        )

    def test_the_star_lives_on_the_appliance(self):
        self.assertIn("_toggleCompulsoryAppliance(applianceId) {", TEMPLATE)
        self.assertIn("this._aiCompulsoryAppliances", TEMPLATE)
        self.assertIn("compulsory_appliance_hint", TEMPLATE)

    def test_the_panel_sends_the_secondaries_and_the_star(self):
        self.assertIn("_compulsoryApplianceIds() {", TEMPLATE)
        # The suggestion request and both detail requests carry main + secondaries.
        self.assertEqual(
            TEMPLATE.count("...(this._selectedSecondaryAppliances || []),"), 3
        )
        self.assertEqual(TEMPLATE.count("compulsory_appliance_ids: this._compulsoryApplianceIds(),"), 3)


from ai_appliance_context import phase_problems, repair_directive  # noqa: E402


def _phase(mode, appliance_id="", number=1):
    return {"mode": mode, "appliance_id": appliance_id, "number": number}


class MachineProseTests(unittest.TestCase):
    """A step is written for a cook, not for the appliance's control panel."""

    def test_a_mode_id_in_the_prose_is_reported(self):
        problems = machine_prose_problems(
            _info(NINJA),
            [
                "Sätt Ninja Combi på combi_roast i 40 minuter.",
                "Låt köttet vila 15 minuter.",
            ],
        )
        self.assertEqual(len(problems), 1)
        self.assertIn("combi_roast", problems[0])
        self.assertIn("control panel", problems[0])

    def test_a_step_a_cook_can_follow_is_not_reported(self):
        self.assertEqual(
            machine_prose_problems(
                _info(NINJA), ["Bryn ytan i stekpannan tills den är mahognybrun."]
            ),
            [],
        )

    def test_the_same_word_outside_the_registry_is_not_a_mode(self):
        self.assertEqual(
            machine_prose_problems(_info(NINJA), ["Rosta potatisen i ugnen."]), []
        )


class PhaseProblemTests(unittest.TestCase):
    """A parsed recipe is measured against the appliances the request carried."""

    def test_a_recipe_that_stays_on_the_primary_has_no_problems(self):
        phases = [_phase("combi_roast", "ninja_combi_ninja_combi")]
        self.assertEqual(
            phase_problems(_info(NINJA, PROBE), "ninja_combi_ninja_combi", phases), []
        )

    def test_an_id_that_was_not_selected_is_reported(self):
        phases = [_phase("combi_roast", "a_kitchen_in_another_house")]
        problems = phase_problems(_info(NINJA), "ninja_combi_ninja_combi", phases)
        self.assertTrue(any("not one of the selected appliances" in p for p in problems))

    def test_a_mode_the_appliance_does_not_publish_is_reported(self):
        phases = [_phase("pressure_cook", "ninja_combi_ninja_combi")]
        problems = phase_problems(_info(NINJA), "ninja_combi_ninja_combi", phases)
        self.assertTrue(any("does not have" in p and "combi_roast" in p for p in problems))

    def test_an_unused_appliance_is_not_a_fault(self):
        # 0.10.8.14: the selection says what is available, not what the dish must
        # contain. Demanding the spare appliances produced invented side dishes.
        phases = [_phase("slow_cook", "custom_crockpot_turbo_express")]
        problems = phase_problems(
            _info(NINJA, STOVETOP, CROCKPOT), "custom_crockpot_turbo_express", phases
        )
        self.assertEqual(problems, [])

    def test_two_appliances_at_work_are_enough(self):
        phases = [
            _phase("slow_cook", "custom_crockpot_turbo_express"),
            _phase("air_fry", "ninja_combi_ninja_combi"),
        ]
        self.assertEqual(
            phase_problems(
                _info(NINJA, STOVETOP, CROCKPOT), "custom_crockpot_turbo_express", phases
            ),
            [],
        )

    def test_parallel_phases_need_their_own_appliance(self):
        phases = [
            _phase("slow_cook", "custom_crockpot_turbo_express"),
            _phase("combi_roast", "ninja_combi_ninja_combi"),
            _phase("pan_fry", "stovetop_hub"),
        ]
        self.assertEqual(
            phase_problems(_info(NINJA, STOVETOP, CROCKPOT), "custom_crockpot_turbo_express", phases),
            [],
        )

    def test_a_phase_without_an_id_is_reported_only_when_several_cook(self):
        phases = [_phase("combi_roast", "")]
        self.assertEqual(
            phase_problems(_info(NINJA), "ninja_combi_ninja_combi", phases), []
        )
        problems = phase_problems(_info(NINJA, STOVETOP), "ninja_combi_ninja_combi", phases)
        self.assertTrue(any("does not name the appliance" in p for p in problems))

    def test_no_appliance_data_means_nothing_to_check(self):
        self.assertEqual(phase_problems(None, None, [_phase("oven", "x")]), [])

    def test_the_repair_block_lists_every_problem(self):
        directive = repair_directive(["one", "two"])
        self.assertIn("REJECTED", directive)
        self.assertIn("- one", directive)
        self.assertIn("- two", directive)
        self.assertIn('"appliance_id"', directive)
        self.assertEqual(repair_directive([]), "")


class PrimaryRuleWordingTests(unittest.TestCase):
    def test_the_primary_cooks_the_main_component_not_every_component(self):
        rule = primary_appliance_rule(_info(NINJA, STOVETOP), "ninja_combi_ninja_combi")
        self.assertIn("main component", rule)
        self.assertIn("cannot roast, brown or crisp", rule)
        self.assertNotIn("ALL 4 recipes MUST", BUILDER)


if __name__ == "__main__":
    unittest.main()
