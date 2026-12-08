"""ESPHome component that serves a MEATER probe to the official app.

The probe is already read by this same board over ``ble_client`` (through a MEATER Block or a
charger that re-advertises itself as a probe). A MEATER Block takes one BLE client, so while the
board holds it the phone cannot -- this component is the other half of that fork: it advertises
and serves the same probe, with the same values, to the phone's MEATER app, while the YAML's
sensors publish those values to Home Assistant.

Only the MEATER+ payload is served (probe type 128), because that is the family whose whole gate
set -- five Plus characteristics and the firmware the app compares against -- has been verified
end to end in the Android emulator (docs/MEATER_BLE_EMULATOR.md). Everything the app writes is
accepted and surfaced to Home Assistant rather than acted on: this is a fork of the data, not a
replacement for the probe.
"""

import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import binary_sensor, text_sensor
from esphome.const import CONF_ID

CODEOWNERS = ["@R00S"]
DEPENDENCIES = ["esp32"]
MULTI_CONF = False

meater_presenter_ns = cg.esphome_ns.namespace("meater_presenter")
MeaterPresenter = meater_presenter_ns.class_("MeaterPresenter", cg.Component)

# The app is a black box here: what it writes is mirrored to Home Assistant so the integration
# can see that a cook was started from the phone, and what it was set to.
CONF_COOK_ACTIVE = "cook_active"
CONF_COOK_SETUP_RAW = "cook_setup_raw"
CONF_LOG_MODE_RAW = "log_mode_raw"
CONF_PROBE_FIRMWARE = "probe_firmware"
CONF_DEVICE_ID = "device_id"
CONF_PROBE_INDEX = "probe_index"
CONF_ADVERTISED_NAME = "advertised_name"
CONF_ADVERTISED_ADDRESS = "advertised_address"
CONF_SOURCE_ADDRESS = "source_address"

CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(): cv.declare_id(MeaterPresenter),
        cv.Optional(CONF_COOK_ACTIVE): binary_sensor.binary_sensor_schema(
            icon="mdi:fire",
        ),
        cv.Optional(CONF_COOK_SETUP_RAW): text_sensor.text_sensor_schema(
            icon="mdi:code-braces",
        ),
        cv.Optional(CONF_LOG_MODE_RAW): text_sensor.text_sensor_schema(
            icon="mdi:code-braces",
        ),
        cv.Optional(CONF_PROBE_FIRMWARE, default="v9.9.9_0"): cv.string,
        cv.Optional(CONF_DEVICE_ID, default="00:00:00:00:00:00:00:01"): cv.string,
        cv.Optional(CONF_PROBE_INDEX, default=1): cv.int_range(min=1, max=4),
        cv.Optional(CONF_ADVERTISED_NAME, default="MEATER"): cv.string,
        cv.Optional(CONF_ADVERTISED_ADDRESS, default=""): cv.string,
        # The block (or charger) this board reads. It exists only so the board can refuse to read
        # itself: several boards all advertise as a MEATER+, and a client that picked one of them
        # up instead of the block would serve the app its own reading as if it were the probe's.
        cv.Optional(CONF_SOURCE_ADDRESS, default=""): cv.string,
    }
).extend(cv.COMPONENT_SCHEMA)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)

    cg.add(var.set_probe_firmware(config[CONF_PROBE_FIRMWARE]))
    cg.add(var.set_device_id(config[CONF_DEVICE_ID]))
    cg.add(var.set_probe_index(config[CONF_PROBE_INDEX]))
    cg.add(var.set_advertised_name(config[CONF_ADVERTISED_NAME]))
    cg.add(var.set_advertised_address(config[CONF_ADVERTISED_ADDRESS]))
    cg.add(var.set_source_address(config[CONF_SOURCE_ADDRESS]))

    if CONF_COOK_ACTIVE in config:
        sens = await binary_sensor.new_binary_sensor(config[CONF_COOK_ACTIVE])
        cg.add(var.set_cook_active_sensor(sens))
    if CONF_COOK_SETUP_RAW in config:
        sens = await text_sensor.new_text_sensor(config[CONF_COOK_SETUP_RAW])
        cg.add(var.set_cook_setup_raw_sensor(sens))
    if CONF_LOG_MODE_RAW in config:
        sens = await text_sensor.new_text_sensor(config[CONF_LOG_MODE_RAW])
        cg.add(var.set_log_mode_raw_sensor(sens))
