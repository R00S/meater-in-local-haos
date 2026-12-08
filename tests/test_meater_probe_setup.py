"""A probe is found from its advertisements, and its address lands in secrets.yaml.

The ESPHome config needs the probe's address at build time, so the only thing Home
Assistant can do is hear the probe and write the address where the build reads it. Both
halves are pure Python here: what an advertisement is, and how the user's secrets file is
edited without disturbing anything else in it.
"""

from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"

# Loaded by path: the package __init__ pulls Home Assistant in, and this module is pure.
_SPEC = importlib.util.spec_from_file_location("meater_setup", COMPONENT / "meater_setup.py")
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
sys.modules["meater_setup"] = _MODULE

meater_setup = _MODULE


class ClassifyProbeTest(unittest.TestCase):
    def test_plus_advertises_its_service(self):
        probe = meater_setup.classify_probe("MEATER", [meater_setup.MEATER_PLUS_SERVICE])
        self.assertEqual(probe["family"], meater_setup.FAMILY_PLUS)
        self.assertEqual(probe["secrets_key"], "meater_mac_address")
        self.assertEqual(probe["yaml_file"], "meater.yaml")
        self.assertTrue(probe["usable"])

    def test_pro_advertises_the_pro_service(self):
        probe = meater_setup.classify_probe(
            "MEATER", [meater_setup.MEATER_PRO_SERVICE.upper()]
        )
        self.assertEqual(probe["family"], meater_setup.FAMILY_PRO)
        self.assertEqual(probe["secrets_key"], "meater_pro_mac_address")
        self.assertEqual(probe["yaml_file"], "meater-pro.yaml")
        self.assertTrue(probe["usable"])

    def test_charger_is_recognised_and_rejected(self):
        probe = meater_setup.classify_probe("", [meater_setup.MEATER_DOCK_SERVICE])
        self.assertEqual(probe["family"], meater_setup.FAMILY_DOCK)
        self.assertFalse(probe["usable"])
        self.assertEqual(probe["error_key"], "probe_is_charger")

    def test_a_charger_that_also_speaks_meater_is_offered_as_the_relay(self):
        # The MEATER+ charger relays its probe and advertises as a MEATER. When both service
        # UUIDs are in the same advertisement, the probe service is the one that can be read.
        probe = meater_setup.classify_probe(
            "MEATER", [meater_setup.MEATER_DOCK_SERVICE, meater_setup.MEATER_PLUS_SERVICE]
        )
        self.assertEqual(probe["family"], meater_setup.FAMILY_PLUS)
        self.assertTrue(probe["usable"])
        self.assertEqual(probe["secrets_key"], "meater_mac_address")

    def test_a_block_relay_is_offered_and_asks_for_the_probe_model(self):
        # A Block / Smart Charger relays a docked probe through the probe's GATT interface but
        # advertises the standard Device Information service, never a MEATER one - the service
        # UUID is only visible after connecting. So the address is a real target and the family
        # has to come from the user.
        probe = meater_setup.classify_probe(
            "MEATER Block",
            [meater_setup.DEVICE_INFO_SERVICE],
            [meater_setup.APPTION_LABS_MANUFACTURER_ID],
        )
        self.assertEqual(probe["family"], meater_setup.FAMILY_RELAY)
        self.assertFalse(probe["usable"])
        self.assertIsNone(probe["secrets_key"])
        self.assertIsNone(probe["error_key"])
        self.assertTrue(meater_setup.needs_family_choice(probe))

    def test_a_block_is_recognised_by_its_name_too(self):
        probe = meater_setup.classify_probe(
            "MEATER Block", manufacturer_ids=[meater_setup.APPTION_LABS_MANUFACTURER_ID]
        )
        self.assertEqual(probe["family"], meater_setup.FAMILY_RELAY)
        self.assertTrue(meater_setup.needs_family_choice(probe))

    def test_a_relay_address_takes_the_family_the_user_chose(self):
        probe = meater_setup.family_probe("AA:BB:CC:DD:EE:10", meater_setup.FAMILY_PRO)
        self.assertTrue(probe["usable"])
        self.assertEqual(probe["secrets_key"], "meater_pro_mac_address")
        self.assertEqual(probe["yaml_file"], "meater-pro.yaml")

    def test_apption_labs_id_alone_asks_for_the_model_instead_of_refusing(self):
        # A proxy that drops the scan response leaves only the manufacturer data, which is
        # exactly the situation the address is still right for.
        probe = meater_setup.classify_probe(
            "", manufacturer_ids=[meater_setup.APPTION_LABS_MANUFACTURER_ID]
        )
        self.assertEqual(probe["family"], meater_setup.FAMILY_UNKNOWN)
        self.assertFalse(probe["usable"])
        self.assertIsNone(probe["error_key"])
        self.assertTrue(meater_setup.needs_family_choice(probe))

    def test_someone_elses_advertisement_is_ignored(self):
        self.assertIsNone(meater_setup.classify_probe("Aranet4", ["f0cd1400-95da-4f4b-8b2a-8a4d0d1a1f0e"]))


class DescribeProbesTest(unittest.TestCase):
    def test_packets_are_merged_per_address_before_the_family_is_decided(self):
        heard: dict = {}
        # The service arrives in one packet and the name in another, which is what a proxy
        # forwards. Neither alone says "MEATER Pro".
        meater_setup.merge_advertisement(
            heard, "aa:bb:cc:dd:ee:01", None, [meater_setup.MEATER_PRO_SERVICE], [], -61
        )
        meater_setup.merge_advertisement(heard, "AA:BB:CC:DD:EE:01", "MEATER", [], [], -58)

        probes = meater_setup.describe_probes(heard)

        self.assertEqual(len(probes), 1)
        self.assertEqual(probes[0]["address"], "AA:BB:CC:DD:EE:01")
        self.assertEqual(probes[0]["family"], meater_setup.FAMILY_PRO)
        self.assertEqual(probes[0]["rssi"], -58)

    def test_usable_probes_come_first(self):
        heard: dict = {}
        meater_setup.merge_advertisement(heard, "AA:BB:CC:DD:EE:02", "MEATER Block")
        meater_setup.merge_advertisement(
            heard, "AA:BB:CC:DD:EE:03", "MEATER", [meater_setup.MEATER_PLUS_SERVICE]
        )

        probes = meater_setup.describe_probes(heard)

        self.assertEqual([probe["address"] for probe in probes], ["AA:BB:CC:DD:EE:03", "AA:BB:CC:DD:EE:02"])

    def test_option_label_says_why_a_charger_cannot_be_used(self):
        probe = meater_setup.classify_probe("", [meater_setup.MEATER_DOCK_SERVICE])
        probe["address"] = "AA:BB:CC:DD:EE:04"
        probe["rssi"] = -70
        label = meater_setup.probe_option_label(probe)
        self.assertIn("AA:BB:CC:DD:EE:04", label)
        self.assertIn("charger", label)


class ExpectedEntitiesTest(unittest.TestCase):
    def test_the_bundled_board_names_decide_the_entity_ids(self):
        plus = meater_setup.expected_entities(meater_setup.FAMILY_PLUS)
        self.assertEqual(plus["temperature_sensor"], "sensor.meater_tip_temperature")
        self.assertEqual(plus["ambient_sensor"], "sensor.meater_ambient_temperature")
        self.assertEqual(plus["battery_sensor"], "sensor.meater_battery_level")

        pro = meater_setup.expected_entities(meater_setup.FAMILY_PRO)
        self.assertEqual(pro["temperature_sensor"], "sensor.meater_pro_tip_temperature")
        self.assertEqual(pro["battery_sensor"], "sensor.meater_pro_battery_level")

    def test_an_unknown_family_names_nothing_rather_than_guessing(self):
        self.assertEqual(meater_setup.expected_entities(None), {})
        self.assertEqual(meater_setup.expected_entities(meater_setup.FAMILY_UNKNOWN), {})
        self.assertEqual(meater_setup.expected_entities(meater_setup.FAMILY_DOCK), {})

    def test_every_prediction_still_matches_the_shipped_yaml(self):
        # The ids are only right while the board name and the sensor names stay as they are, so
        # this reads the files the user actually flashes instead of trusting the constants.
        root = Path(__file__).resolve().parents[1]
        leaves = {
            "temperature_sensor": "tip temperature",
            "ambient_sensor": "ambient temperature",
            "battery_sensor": "battery level",
        }
        for family, wrapper, fragment, board in (
            (meater_setup.FAMILY_PLUS, "meater.yaml", "meater-plus-probe.yaml", "meater"),
            (meater_setup.FAMILY_PRO, "meater-pro.yaml", "meater-pro-probe.yaml", "meater-pro"),
        ):
            self.assertEqual(meater_setup.BOARD_NAME_BY_FAMILY[family], board)
            self.assertIn(
                f"  name: {board}\n", (root / wrapper).read_text(encoding="utf-8").lower()
            )
            text = (root / fragment).read_text(encoding="utf-8")
            label = "MEATER Pro " if family == meater_setup.FAMILY_PRO else "MEATER "
            entities = meater_setup.expected_entities(family)
            prefix = f"sensor.{board.replace('-', '_')}_"
            for role, leaf in leaves.items():
                self.assertEqual(entities[role], f"{prefix}{leaf.replace(' ', '_')}")
                self.assertIn(f'name: "{label}{leaf}${{suffix}}"', text, role)


class SeveralProbesTest(unittest.TestCase):
    def test_the_first_probe_of_a_family_takes_the_plain_key(self):
        self.assertEqual(
            meater_setup.next_secrets_key("plus", "", "AA:BB:CC:DD:EE:01"),
            "meater_mac_address",
        )

    def test_a_second_probe_gets_the_next_number_instead_of_overwriting_the_first(self):
        text = 'meater_pro_mac_address: "AA:BB:CC:DD:EE:01"\n'
        self.assertEqual(
            meater_setup.next_secrets_key("pro", text, "AA:BB:CC:DD:EE:02"),
            "meater_pro_mac_address_2",
        )

        text += 'meater_pro_mac_address_2: "AA:BB:CC:DD:EE:02"\n'
        self.assertEqual(
            meater_setup.next_secrets_key("pro", text, "AA:BB:CC:DD:EE:03"),
            "meater_pro_mac_address_3",
        )

    def test_a_probe_that_is_already_in_the_file_keeps_its_slot(self):
        text = (
            'meater_mac_address: "AA:BB:CC:DD:EE:01"\n'
            'meater_mac_address_2: "AA:BB:CC:DD:EE:02"\n'
        )
        self.assertEqual(
            meater_setup.next_secrets_key("plus", text, "AA:BB:CC:DD:EE:02"),
            "meater_mac_address_2",
        )

    def test_the_other_familys_keys_do_not_take_a_slot(self):
        text = 'meater_pro_mac_address: "AA:BB:CC:DD:EE:01"\n'
        self.assertEqual(
            meater_setup.next_secrets_key("plus", text, "AA:BB:CC:DD:EE:02"),
            "meater_mac_address",
        )

    def test_each_slot_names_the_file_that_reads_it(self):
        self.assertEqual(meater_setup.yaml_file_for_slot("plus", 1), "meater.yaml")
        self.assertEqual(meater_setup.yaml_file_for_slot("plus", 2), "meater-two.yaml")
        self.assertEqual(meater_setup.yaml_file_for_slot("pro", 1), "meater-pro.yaml")
        self.assertEqual(meater_setup.yaml_file_for_slot("pro", 2), "meater-pro-two.yaml")
        self.assertEqual(meater_setup.yaml_file_for_slot("plus", 3), "meater.yaml")
        self.assertIsNone(meater_setup.yaml_file_for_slot("block", 1))

    def test_the_two_probe_files_include_one_probe_block_per_probe(self):
        root = Path(__file__).resolve().parents[1]
        for filename, fragment in (
            ("meater-two.yaml", "meater-plus-probe.yaml"),
            ("meater-pro-two.yaml", "meater-pro-probe.yaml"),
        ):
            text = (root / filename).read_text(encoding="utf-8")
            self.assertEqual(text.count(f"file: {fragment}"), 2, filename)
            self.assertIn('idx: 1', text)
            self.assertIn('idx: 2', text)
            self.assertIn('suffix: " 2"', text)
            self.assertEqual(text.count("ble_client:"), 1, filename)
            self.assertEqual(text.count("  - mac_address: !secret"), 2, filename)

    def test_a_slot_is_read_back_from_its_key(self):
        self.assertEqual(meater_setup.secrets_key_slot("meater_mac_address"), 1)
        self.assertEqual(meater_setup.secrets_key_slot("meater_pro_mac_address_7"), 7)
        self.assertEqual(meater_setup.secrets_key_slot("wifi_ssid"), 0)

    def test_a_numbered_key_is_written_the_same_way(self):
        updated = meater_setup.update_secrets_text(
            "", "meater_pro_mac_address_2", "AA:BB:CC:DD:EE:02"
        )
        self.assertIn('meater_pro_mac_address_2: "AA:BB:CC:DD:EE:02"', updated)
        with self.assertRaises(ValueError):
            meater_setup.update_secrets_text("", "meater_mac_address_x", "AA:BB:CC:DD:EE:02")

    def test_the_second_probe_gets_the_same_board_with_a_number(self):
        second = meater_setup.expected_entities("pro", 2)
        self.assertEqual(second["temperature_sensor"], "sensor.meater_pro_tip_temperature_2")
        self.assertEqual(second["ambient_sensor"], "sensor.meater_pro_ambient_temperature_2")
        # A third probe has no shipped file, so nothing is claimed for it.
        self.assertEqual(meater_setup.expected_entities("pro", 3), {})


class FamilyChoiceTest(unittest.TestCase):
    def test_the_chosen_family_supplies_the_key_and_the_file(self):
        probe = meater_setup.family_probe(
            "aa:bb:cc:dd:ee:0f", meater_setup.FAMILY_PRO, "MEATER", -78
        )

        self.assertEqual(probe["address"], "AA:BB:CC:DD:EE:0F")
        self.assertEqual(probe["secrets_key"], "meater_pro_mac_address")
        self.assertEqual(probe["yaml_file"], "meater-pro.yaml")
        self.assertTrue(probe["usable"])

    def test_the_picker_offers_only_families_that_take_an_address(self):
        self.assertEqual(
            set(meater_setup.FAMILY_CHOICE_LABELS),
            {meater_setup.FAMILY_PLUS, meater_setup.FAMILY_PRO},
        )
        with self.assertRaises(ValueError):
            meater_setup.family_probe("AA:BB:CC:DD:EE:0F", meater_setup.FAMILY_DOCK)
        with self.assertRaises(ValueError):
            meater_setup.family_probe("AA:BB:CC:DD:EE:0F", meater_setup.FAMILY_UNKNOWN)

    def test_a_service_data_field_counts_as_the_advertised_service(self):
        heard: dict = {}
        meater_setup.merge_advertisement(
            heard,
            "AA:BB:CC:DD:EE:10",
            "MEATER",
            [],
            [],
            -60,
            {meater_setup.MEATER_PLUS_SERVICE: b"\x01"},
        )

        probes = meater_setup.describe_probes(heard)

        self.assertEqual(probes[0]["family"], meater_setup.FAMILY_PLUS)

    def test_an_unknown_model_says_the_user_picks_it(self):
        probe = meater_setup.classify_probe(
            "", manufacturer_ids=[meater_setup.APPTION_LABS_MANUFACTURER_ID]
        )
        probe["address"] = "B8:1F:5E:44:EC:8D"
        probe["rssi"] = -78

        label = meater_setup.probe_option_label(probe)

        self.assertIn("B8:1F:5E:44:EC:8D", label)
        self.assertIn("pick", label)


class UpdateSecretsTextTest(unittest.TestCase):
    def test_missing_key_is_appended_with_a_header(self):
        text = 'wifi_ssid: "hemma"\nota_password: "x"\n'

        updated = meater_setup.update_secrets_text(text, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

        self.assertTrue(updated.startswith(text))
        self.assertIn("# MEATER probe address", updated)
        self.assertIn('meater_mac_address: "AA:BB:CC:DD:EE:FF"', updated)

    def test_existing_key_is_replaced_in_place_and_comments_survive(self):
        text = (
            "# mina nycklar\n"
            'meater_mac_address: "11:22:33:44:55:66"\n'
            'meater_pro_mac_address: "AA:AA:AA:AA:AA:AA"\n'
            "\n"
            "# wifi\n"
            'wifi_ssid: "hemma"\n'
        )

        updated = meater_setup.update_secrets_text(text, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

        self.assertIn('# mina nycklar', updated)
        self.assertIn('# wifi', updated)
        self.assertIn('wifi_ssid: "hemma"', updated)
        self.assertIn('meater_mac_address: "AA:BB:CC:DD:EE:FF"', updated)
        # The other family's key is untouched.
        self.assertIn('meater_pro_mac_address: "AA:AA:AA:AA:AA:AA"', updated)
        self.assertEqual(updated.count("meater_mac_address"), 1)

    def test_crlf_endings_survive(self):
        text = 'wifi_ssid: "hemma"\r\nmeater_mac_address: "11:22:33:44:55:66"\r\n'

        updated = meater_setup.update_secrets_text(text, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

        self.assertIn('meater_mac_address: "AA:BB:CC:DD:EE:FF"\r\n', updated)
        self.assertNotIn("\n\n", updated.replace("\r\n", "\n"))

    def test_commented_out_key_is_not_treated_as_the_key(self):
        text = '# meater_mac_address: "11:22:33:44:55:66"\n'

        updated = meater_setup.update_secrets_text(text, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

        self.assertIn('# meater_mac_address: "11:22:33:44:55:66"', updated)
        self.assertIn('meater_mac_address: "AA:BB:CC:DD:EE:FF"', updated)

    def test_an_unknown_key_or_bad_address_is_refused(self):
        with self.assertRaises(ValueError):
            meater_setup.update_secrets_text("", "wifi_password", "AA:BB:CC:DD:EE:FF")
        with self.assertRaises(ValueError):
            meater_setup.update_secrets_text("", "meater_mac_address", "not-a-mac")

    def test_unchanged_text_is_byte_identical(self):
        text = 'meater_mac_address: "AA:BB:CC:DD:EE:FF"\n'
        self.assertEqual(
            meater_setup.update_secrets_text(text, "meater_mac_address", "AA:BB:CC:DD:EE:FF"),
            text,
        )


class WriteSecretsFileTest(unittest.TestCase):
    def test_writes_backup_and_keeps_the_rest_of_the_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "secrets.yaml"
            path.write_text('wifi_ssid: "hemma"\n', encoding="utf-8")

            result = meater_setup.write_secrets_file(path, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

            self.assertTrue(result["changed"])
            self.assertEqual(result["key"], "meater_mac_address")
            self.assertEqual(Path(result["backup"]).read_text(encoding="utf-8"), 'wifi_ssid: "hemma"\n')
            self.assertIn('wifi_ssid: "hemma"', path.read_text(encoding="utf-8"))
            self.assertIn('meater_mac_address: "AA:BB:CC:DD:EE:FF"', path.read_text(encoding="utf-8"))
            self.assertFalse(path.with_name("secrets.yaml.tmp").exists())

    def test_second_write_of_the_same_value_changes_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "secrets.yaml"

            first = meater_setup.write_secrets_file(path, "meater_mac_address", "AA:BB:CC:DD:EE:FF")
            second = meater_setup.write_secrets_file(path, "meater_mac_address", "AA:BB:CC:DD:EE:FF")

            self.assertTrue(first["changed"])
            self.assertFalse(second["changed"])
            self.assertIsNone(second["backup"])

    def test_missing_file_is_created_under_the_expected_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "esphome" / "secrets.yaml"

            meater_setup.write_secrets_file(path, "meater_pro_mac_address", "AA:BB:CC:DD:EE:01")

            self.assertIn('meater_pro_mac_address: "AA:BB:CC:DD:EE:01"', path.read_text(encoding="utf-8"))

    def test_default_path_is_the_esphome_component_directory(self):
        self.assertEqual(
            meater_setup.default_secrets_path("/config"), "/config/esphome/secrets.yaml"
        )


class PresenterFileChoiceTest(unittest.TestCase):
    """The flow offers three presenter files, so the labels and the files must stay tied."""

    def test_default_and_unknown_choice_mean_the_plus_file(self) -> None:
        self.assertEqual(meater_setup.presenter_file(None), "meater-presenter.yaml")
        self.assertEqual(meater_setup.presenter_file(""), "meater-presenter.yaml")
        self.assertEqual(meater_setup.presenter_file("nonsense"), "meater-presenter.yaml")

    def test_every_label_has_a_file(self) -> None:
        self.assertEqual(
            set(meater_setup.PRESENTER_DEVICE_LABELS),
            set(meater_setup.PRESENTER_FILE_BY_DEVICE),
        )

    def test_every_choice_names_a_file_that_exists(self) -> None:
        root = Path(__file__).resolve().parent.parent
        for device in meater_setup.PRESENTER_DEVICE_LABELS:
            name = meater_setup.presenter_file(device)
            self.assertTrue((root / name).is_file(), name)
            self.assertEqual(
                meater_setup.board_name_for_presenter(device), name.removesuffix(".yaml")
            )

    def test_chosen_file_moves_the_entity_candidates(self) -> None:
        candidates = meater_setup.entity_candidates(
            meater_setup.FAMILY_PRESENTER, 1, "meater-presenter-2plus"
        )
        for ids in candidates.values():
            self.assertTrue(ids[0].startswith("sensor.meater_presenter_2plus_"), ids[0])


if __name__ == "__main__":
    unittest.main()


class PresenterEntityCandidatesTest(unittest.TestCase):
    """The presenter is the one family whose sensor name repeats the board's first word."""

    def test_presenter_tries_the_repeated_form_first(self) -> None:
        candidates = meater_setup.entity_candidates(meater_setup.FAMILY_PRESENTER)
        self.assertEqual(
            candidates["temperature_sensor"][0],
            "sensor.meater_presenter_meater_tip_temperature",
        )
        # A board named so the two halves do line up still has to be found.
        self.assertIn(
            "sensor.meater_presenter_tip_temperature", candidates["temperature_sensor"]
        )

    def test_plus_keeps_the_short_form_first(self) -> None:
        self.assertEqual(
            meater_setup.expected_entities(meater_setup.FAMILY_PLUS)["temperature_sensor"],
            "sensor.meater_tip_temperature",
        )
