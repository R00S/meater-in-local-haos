"""The appliance the cook selected drives the recipe, in all four ways it is picked.

Reported from the panel: a Ninja Combi recipe came back as a plain oven roast that
merely named the appliance. The request carried the appliance id, but the prompt
received a blank name (the registry entry has no brand and no model) and none of
its modes, so the model fell back to a generic oven.
"""

from __future__ import annotations

import importlib.util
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

appliance_display_name = _MODULE.appliance_display_name
compulsory_appliance_rule = _MODULE.compulsory_appliance_rule
equipment_block = _MODULE.equipment_block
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

    def test_secondaries_are_listed_as_available_not_primary(self):
        block = equipment_block(_info(NINJA, STOVETOP, PROBE), "ninja_combi_ninja_combi")
        primary_line = next(line for line in block.splitlines() if "Ninja Combi" in line)
        self.assertIn("PRIMARY", primary_line)
        self.assertNotIn("available", primary_line)
        for other in ("Induction hub", "MEATER+"):
            line = next(line for line in block.splitlines() if other in line)
            self.assertIn("not the primary appliance", line)

    def test_a_mode_the_entry_does_not_publish_is_never_listed(self):
        block = equipment_block(_info(STOVETOP))
        self.assertIn("pan_fry", block)
        self.assertNotIn("combi_roast", block)


class PrimaryRuleTests(unittest.TestCase):
    def test_the_main_appliance_is_named_and_its_phases_are_demanded(self):
        rule = primary_appliance_rule(_info(NINJA, STOVETOP), "ninja_combi_ninja_combi")
        self.assertIn("Ninja Combi", rule)
        self.assertIn('"phases" MUST set "mode"', rule)
        self.assertIn("Do NOT write a generic oven recipe", rule)

    def test_no_main_appliance_and_unknown_ids_say_nothing(self):
        self.assertEqual(primary_appliance_rule(_info(NINJA), None), "")
        self.assertEqual(primary_appliance_rule(_info(NINJA), "gone"), "")
        self.assertEqual(primary_appliance_rule(None, "ninja_combi_ninja_combi"), "")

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
            self.assertIn("compulsory_appliance_rule(", prompt)

    def test_the_slice_carries_the_modes_with_their_ranges(self):
        info = BUILDER[BUILDER.index("async def _get_appliance_info") : BUILDER.index("def _build_suggestion_prompt")]
        self.assertIn('"display_name": getattr(feature, "display_name"', info)
        self.assertIn('detail["temperature_range_c"]', info)
        self.assertIn('entry["display_name"] = appliance_display_name(entry)', info)

    def test_the_api_forwards_the_compulsory_ids_on_both_routes(self):
        self.assertEqual(API.count('compulsory_appliance_ids=data.get("compulsory_appliance_ids")'), 2)

    def test_the_panel_sends_the_secondaries_and_the_star(self):
        self.assertIn("_compulsoryApplianceIds() {", TEMPLATE)
        # The suggestion request and both detail requests carry main + secondaries.
        self.assertEqual(
            TEMPLATE.count("...(this._selectedSecondaryAppliances || []),"), 3
        )
        self.assertEqual(TEMPLATE.count("compulsory_appliance_ids: this._compulsoryApplianceIds(),"), 3)


if __name__ == "__main__":
    unittest.main()
