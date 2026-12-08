"""Config flow for Kitchen Cooking Engine integration.

Last Updated: 14 Jan 2026, 01:00 CET
Last Change: Added feature editing UI to all predefined appliance options flows
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    CONF_TEMPERATURE_SENSOR,
    CONF_AMBIENT_SENSOR,
    CONF_AUTO_SHUTOFF,
    CONF_AUTO_START,
    CONF_BATTERY_SENSOR,
    CONF_TEMPERATURE_UNIT,
    CONF_INDICATOR_LIGHT,
    CONF_NOTIFY_SERVICE,
    CONF_POWER_OUTLET,
    CONF_START_BUTTON,
    CONF_TTS_ENTITY,
    CONF_MEDIA_PLAYER,
    CONF_PERSISTENT_NOTIFICATIONS,
    DOMAIN,
    TEMP_CELSIUS,
    TEMP_FAHRENHEIT,
)
from . import meater_setup
from .features.catalog import FEATURE_CATALOG

_LOGGER = logging.getLogger(__name__)

# Phase 3.2: Appliance type constants
CONF_APPLIANCE_TYPE = "appliance_type"
CONF_APPLIANCE_NAME = "name"
CONF_HAS_CONVECTION = "has_convection"
CONF_HAS_GRILL = "has_grill"
CONF_STOVE_TYPE = "type"
CONF_NUM_BURNERS = "num_burners"
CONF_MICROWAVE_WATTAGE = "wattage"
CONF_HAS_SENSOR_COOK = "has_sensor"
CONF_MULTIFRY_BOWL_TYPE = "bowl_type"

# MEATER probe setup: hear the probe's advertisements, then write its address where the
# ESPHome build reads it (meater_setup.py does the work, Bluetooth does the hearing).
CONF_PROBE_ADDRESS = "probe_address"
CONF_PROBE_FAMILY = "probe_family"
CONF_WRITE_SECRETS = "write_secrets"
CONF_SECRETS_PATH = "secrets_path"
PROBE_SKIP = "__skip__"
# The two ways a probe reaches this integration. The first is the board that reads the probe and
# serves it on to the official app as well; the second is any sensor that already carries the
# reading, whoever made it. Both end in a config entry; only the first writes an address.
CONF_PROBE_PATH = "probe_path"
# Which presenter file the user will flash. It decides what the MEATER app is shown, never what
# the board reads, so it is asked once and recorded with the entry.
CONF_PRESENTER_DEVICE = "presenter_device"
PROBE_PATH_ESP32 = "meater_esp32"
PROBE_PATH_ENTITIES = "entities"
PROBE_PATH_LABELS = {
    PROBE_PATH_ESP32: "MEATER via our ESP32 board (relay, and the app keeps working)",
    PROBE_PATH_ENTITIES: "Sensors that already exist (any brand, MEATER included)",
}
# A probe's name and service arrive in the scan response, which a proxy forwards only some of
# the time; a few more seconds is what turns "model not reported" into a classified probe.
PROBE_LISTEN_SECONDS = 12

# Custom appliance feature configuration
CONF_FEATURES = "features"  # New: stores {"feature_name": "standard"|"modified"|"special"}
CONF_FEATURE_NOTES = "feature_notes"  # Stores {"feature_name": "user description of modification"}

# Feature type options for UI
FEATURE_TYPE_STANDARD = "standard"
FEATURE_TYPE_MODIFIED = "modified"
FEATURE_TYPE_SPECIAL = "special"
FEATURE_TYPE_OPTIONS = [FEATURE_TYPE_STANDARD, FEATURE_TYPE_MODIFIED, FEATURE_TYPE_SPECIAL]

# Appliance type options
APPLIANCE_TYPE_MEATER_PLUS = "meater_plus"
APPLIANCE_TYPE_NINJA_COMBI = "ninja_combi"
APPLIANCE_TYPE_MULTIFRY = "multifry"
APPLIANCE_TYPE_STANDARD_OVEN = "standard_oven"
APPLIANCE_TYPE_STOVETOP = "stovetop"
APPLIANCE_TYPE_MICROWAVE = "microwave"
APPLIANCE_TYPE_CUSTOM = "custom"

APPLIANCE_TYPES = {
    APPLIANCE_TYPE_MEATER_PLUS: "Temperature probe (MEATER via ESP32, or existing sensors)",
    APPLIANCE_TYPE_NINJA_COMBI: "Ninja Combi SFP700EU",
    APPLIANCE_TYPE_MULTIFRY: "De'Longhi MultiFry FH1394",
    APPLIANCE_TYPE_STANDARD_OVEN: "Standard Oven",
    APPLIANCE_TYPE_STOVETOP: "Stovetop",
    APPLIANCE_TYPE_MICROWAVE: "Microwave Oven",
    APPLIANCE_TYPE_CUSTOM: "Custom Appliance",
}

# Default features for each predefined appliance type
# Maps appliance_type -> {feature_name: feature_type}
APPLIANCE_DEFAULT_FEATURES = {
    APPLIANCE_TYPE_NINJA_COMBI: {
        "oven": FEATURE_TYPE_STANDARD,
        "convection": FEATURE_TYPE_STANDARD,
        "air_fry": FEATURE_TYPE_STANDARD,
        "steam": FEATURE_TYPE_STANDARD,
        "prove": FEATURE_TYPE_STANDARD,
        "sear": FEATURE_TYPE_MODIFIED,
        "grill": FEATURE_TYPE_MODIFIED,
        "bake": FEATURE_TYPE_STANDARD,
        "roast": FEATURE_TYPE_STANDARD,
        "slow_cook": FEATURE_TYPE_MODIFIED,
        "combi_crisp": FEATURE_TYPE_SPECIAL,
        "combi_bake": FEATURE_TYPE_SPECIAL,
        "combi_roast": FEATURE_TYPE_SPECIAL,
        "combi_meal": FEATURE_TYPE_SPECIAL,
    },
    APPLIANCE_TYPE_MULTIFRY: {
        "casserole_risotto": FEATURE_TYPE_MODIFIED,
        "fry": FEATURE_TYPE_MODIFIED,
        "roast": FEATURE_TYPE_STANDARD,
        "gratin_grill": FEATURE_TYPE_STANDARD,
        "pizza_bread": FEATURE_TYPE_STANDARD,
        "dessert": FEATURE_TYPE_MODIFIED,
        "air_fry": FEATURE_TYPE_MODIFIED,
        "pan_fry": FEATURE_TYPE_MODIFIED,
        "sear": FEATURE_TYPE_MODIFIED,
    },
    APPLIANCE_TYPE_STANDARD_OVEN: {
        "oven": FEATURE_TYPE_STANDARD,
        "bake": FEATURE_TYPE_STANDARD,
        "broil": FEATURE_TYPE_STANDARD,
        "roast": FEATURE_TYPE_STANDARD,
        "convection": FEATURE_TYPE_STANDARD,  # Optional - based on has_convection
        "grill": FEATURE_TYPE_STANDARD,        # Optional - based on has_grill
    },
    APPLIANCE_TYPE_STOVETOP: {
        "pan_fry": FEATURE_TYPE_STANDARD,
        "sear": FEATURE_TYPE_STANDARD,
        "boil": FEATURE_TYPE_STANDARD,
        "simmer": FEATURE_TYPE_STANDARD,
        "saute": FEATURE_TYPE_STANDARD,
    },
    APPLIANCE_TYPE_MICROWAVE: {
        "microwave": FEATURE_TYPE_MODIFIED,
        "defrost": FEATURE_TYPE_MODIFIED,
        "reheat": FEATURE_TYPE_STANDARD,
        "sensor_cook": FEATURE_TYPE_MODIFIED,  # Optional - based on has_sensor
        "convection_microwave": FEATURE_TYPE_MODIFIED,  # Optional - based on has_convection
        "bake": FEATURE_TYPE_MODIFIED,  # Optional - based on has_convection
    },
}


def _build_feature_schema_dict(
    appliance_type: str,
    current_features: dict[str, str] | None = None,
    appliance_config: dict[str, Any] | None = None
) -> dict:
    """Build schema dictionary with feature editing for predefined appliances.
    
    Args:
        appliance_type: Type of appliance (ninja_combi, multifry, etc.)
        current_features: Currently configured features from config (overrides only)
        appliance_config: Current appliance configuration (for conditional features)
        
    Returns:
        Dictionary to be used in vol.Schema()
    """
    schema_dict = {}
    
    # Get default features for this appliance type
    default_features = APPLIANCE_DEFAULT_FEATURES.get(appliance_type, {})
    if not default_features:
        return schema_dict
    
    # Merge current features with defaults
    if current_features is None:
        current_features = {}
    
    # Filter features based on appliance configuration (for conditional features)
    features_to_show = dict(default_features)
    
    if appliance_type == APPLIANCE_TYPE_STANDARD_OVEN and appliance_config:
        # Only show convection if has_convection is True
        if not appliance_config.get(CONF_HAS_CONVECTION, False):
            features_to_show.pop("convection", None)
        # Only show grill if has_grill is True
        if not appliance_config.get(CONF_HAS_GRILL, False):
            features_to_show.pop("grill", None)
    
    elif appliance_type == APPLIANCE_TYPE_MICROWAVE and appliance_config:
        # Only show sensor_cook if has_sensor is True
        if not appliance_config.get(CONF_HAS_SENSOR_COOK, False):
            features_to_show.pop("sensor_cook", None)
        # Only show convection features if has_convection is True
        if not appliance_config.get(CONF_HAS_CONVECTION, False):
            features_to_show.pop("convection_microwave", None)
            features_to_show.pop("bake", None)
    
    # Sort features alphabetically for better UX
    sorted_features = sorted(features_to_show.items(), key=lambda x: x[0])
    
    for feature_name, default_type in sorted_features:
        # Check if feature exists in catalog
        if feature_name not in FEATURE_CATALOG:
            continue
        
        feature_def = FEATURE_CATALOG[feature_name]
        
        # Determine if feature is currently enabled
        # Feature is enabled if it's in the config overrides OR if it's explicitly disabled
        # For new configs: default features start as enabled
        # For existing configs: check if feature was explicitly disabled (value is None or False)
        if current_features:
            # Existing config: check if explicitly disabled
            is_enabled = current_features.get(feature_name) is not None
        else:
            # New config: all default features start enabled
            is_enabled = True
        
        current_type = current_features.get(feature_name, default_type)
        
        # Add checkbox for enabling/disabling the feature
        schema_dict[vol.Optional(
            f"feature_enabled_{feature_name}", 
            default=is_enabled
        )] = bool
        
        # Add dropdown for selecting feature type
        schema_dict[vol.Optional(
            f"feature_type_{feature_name}", 
            default=current_type
        )] = vol.In({
            FEATURE_TYPE_STANDARD: "Standard (use recipes as-is)",
            FEATURE_TYPE_MODIFIED: "Modified (auto-adapt recipes)",
            FEATURE_TYPE_SPECIAL: "Special (needs specific recipes)"
        })
    
    return schema_dict


class KitchenCookingEngineConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Kitchen Cooking Engine."""

    VERSION = 2  # Incremented for Phase 3.2

    def __init__(self) -> None:
        """Initialize the config flow."""
        self._selected_appliance_type: str | None = None
        self._config_data: dict[str, Any] = {}
        self._probes: list[dict[str, Any]] | None = None
        self._pending_probe: dict[str, Any] | None = None
        self._pending_input: dict[str, Any] = {}
        self._probe_address: str = ""
        self._probe_family: str = ""
        self._probe_label: str = ""
        self._secrets_key: str = ""
        self._probe_slot: int = 1
        self._listen_note: str = ""
        self._secrets_result: dict[str, Any] | None = None
        self._probe_summary: str = ""
        # What the user confirmed the flashed board publishes. Empty until the picker has run.
        self._presenter_entities: dict[str, str] = {}
        # Which of the three presenter files this board will run; the default until asked.
        self._presenter_device: str = meater_setup.DEFAULT_PRESENTER_DEVICE

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Handle the initial step - appliance type selection."""
        errors: dict[str, str] = {}

        if user_input is not None:
            self._selected_appliance_type = user_input[CONF_APPLIANCE_TYPE]
            self._config_data[CONF_APPLIANCE_TYPE] = self._selected_appliance_type
            
            # Route to appropriate configuration step
            if self._selected_appliance_type == APPLIANCE_TYPE_MEATER_PLUS:
                return await self.async_step_probe_path()
            elif self._selected_appliance_type == APPLIANCE_TYPE_NINJA_COMBI:
                return await self.async_step_ninja_combi()
            elif self._selected_appliance_type == APPLIANCE_TYPE_MULTIFRY:
                return await self.async_step_multifry()
            elif self._selected_appliance_type == APPLIANCE_TYPE_STANDARD_OVEN:
                return await self.async_step_standard_oven()
            elif self._selected_appliance_type == APPLIANCE_TYPE_STOVETOP:
                return await self.async_step_stovetop()
            elif self._selected_appliance_type == APPLIANCE_TYPE_MICROWAVE:
                return await self.async_step_microwave()
            elif self._selected_appliance_type == APPLIANCE_TYPE_CUSTOM:
                return await self.async_step_custom()

        # Show appliance type selection form
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_TYPE): vol.In(APPLIANCE_TYPES),
                }
            ),
            errors=errors,
            description_placeholders={
                "info": "Select the type of appliance to add to your kitchen."
            },
        )

    async def async_step_probe_path(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Ask which of the two probe paths this is, before anything else about it is asked.

        Adding a MEATER became a discovery flow of its own, which quietly dropped the older way
        of pointing the integration at sensors that already exist — the one a user with another
        brand, or with a MEATER the cloud integration reads, still needs. Both are offered here.
        """
        if user_input is not None:
            if user_input.get(CONF_PROBE_PATH) == PROBE_PATH_ENTITIES:
                return await self.async_step_probe_entities()
            return await self.async_step_meater_probe()

        return self.async_show_form(
            step_id="probe_path",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PROBE_PATH, default=PROBE_PATH_ESP32): vol.In(
                        PROBE_PATH_LABELS
                    ),
                }
            ),
        )

    async def async_step_probe_entities(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Take the sensors a probe already publishes, with no board of ours involved."""
        errors: dict[str, str] = {}

        if user_input is not None:
            temperature_sensor = (user_input.get(CONF_TEMPERATURE_SENSOR) or "").strip()
            if not temperature_sensor or self.hass.states.get(temperature_sensor) is None:
                errors[CONF_TEMPERATURE_SENSOR] = "sensor_not_found"
            else:
                self._config_data.update(
                    {
                        CONF_APPLIANCE_TYPE: APPLIANCE_TYPE_MEATER_PLUS,
                        CONF_TEMPERATURE_SENSOR: temperature_sensor,
                        CONF_AMBIENT_SENSOR: (user_input.get(CONF_AMBIENT_SENSOR) or "").strip(),
                        CONF_BATTERY_SENSOR: (user_input.get(CONF_BATTERY_SENSOR) or "").strip(),
                        CONF_INDICATOR_LIGHT: (user_input.get(CONF_INDICATOR_LIGHT) or "").strip(),
                        CONF_NOTIFY_SERVICE: (user_input.get(CONF_NOTIFY_SERVICE) or "").strip(),
                        CONF_TTS_ENTITY: (user_input.get(CONF_TTS_ENTITY) or "").strip(),
                        CONF_MEDIA_PLAYER: (user_input.get(CONF_MEDIA_PLAYER) or "").strip(),
                        CONF_PERSISTENT_NOTIFICATIONS: user_input.get(
                            CONF_PERSISTENT_NOTIFICATIONS, True
                        ),
                        CONF_TEMPERATURE_UNIT: user_input.get(
                            CONF_TEMPERATURE_UNIT, TEMP_CELSIUS
                        ),
                        CONF_AUTO_SHUTOFF: True,
                        CONF_AUTO_START: False,
                    }
                )
                await self.async_set_unique_id(f"kce_{temperature_sensor}")
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=user_input.get(CONF_APPLIANCE_NAME)
                    or temperature_sensor,
                    data=self._config_data,
                )

        return self.async_show_form(
            step_id="probe_entities",
            data_schema=vol.Schema(
                {
                    vol.Optional(CONF_APPLIANCE_NAME, default=""): str,
                    vol.Required(CONF_TEMPERATURE_SENSOR): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Optional(CONF_AMBIENT_SENSOR, default=""): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Optional(CONF_BATTERY_SENSOR, default=""): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Optional(CONF_INDICATOR_LIGHT, default=""): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain=["light", "switch"])
                    ),
                    vol.Optional(CONF_NOTIFY_SERVICE, default=""): str,
                    vol.Optional(CONF_TTS_ENTITY, default=""): str,
                    vol.Optional(CONF_MEDIA_PLAYER, default=""): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="media_player")
                    ),
                    vol.Optional(CONF_PERSISTENT_NOTIFICATIONS, default=True): bool,
                    vol.Required(
                        CONF_TEMPERATURE_UNIT, default=TEMP_CELSIUS
                    ): vol.In([TEMP_CELSIUS, TEMP_FAHRENHEIT]),
                }
            ),
            errors=errors,
            description_placeholders={
                "hint": (
                    "Any sensor works: another brand, a template sensor, a MEATER the cloud "
                    "integration already reads. Nothing is written to secrets.yaml here."
                )
            },
        )

    async def async_step_meater_probe(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Offer the MEATER probes heard over Bluetooth and save the chosen address.

        The probe advertises its address, its name and its service without being connected,
        so nothing here touches the probe. What the user would otherwise do in a third-party
        scanner app is done by Home Assistant's Bluetooth integration, and the result lands
        in the file the ESPHome build reads.
        """
        errors: dict[str, str] = {}

        if user_input is None:
            if self._probes is None:
                await self._async_hear_probes()
        else:
            address = user_input.get(CONF_PROBE_ADDRESS, PROBE_SKIP)
            probe = next(
                (found for found in self._probes or [] if found["address"] == address),
                None,
            )
            if address == PROBE_SKIP:
                self._probe_summary = (
                    "No address was written. You can run this again once a Bluetooth proxy is "
                    "online, or fill the key in secrets.yaml yourself."
                )
            elif probe is None:
                errors[CONF_PROBE_ADDRESS] = "no_probes_found"
            elif meater_setup.needs_family_choice(probe):
                # The address is certain and only the scan response that names the model was
                # dropped. Refusing here would leave the user with a probe whose address is
                # right in front of them, so ask which probe it is instead.
                self._pending_probe = probe
                self._pending_input = dict(user_input)
                return await self.async_step_meater_probe_family()
            elif not probe["usable"]:
                errors[CONF_PROBE_ADDRESS] = probe["error_key"]
            else:
                errors.update(await self._async_write_probe_address(probe, user_input))
                if not errors:
                    return await self.async_step_meater_esp32_flash()

        options = {PROBE_SKIP: "Not now — continue without the address"}
        for probe in self._probes or []:
            options[probe["address"]] = meater_setup.probe_option_label(probe)
        described = self._probes or []
        default_address = next(
            (probe["address"] for probe in described if probe["usable"]),
            described[0]["address"] if described else PROBE_SKIP,
        )

        return self.async_show_form(
            step_id="meater_probe",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PROBE_ADDRESS, default=default_address): vol.In(options),
                    vol.Optional(CONF_WRITE_SECRETS, default=True): bool,
                    vol.Optional(
                        CONF_SECRETS_PATH,
                        default=meater_setup.default_secrets_path(self.hass.config.config_dir),
                    ): str,
                }
            ),
            errors=errors,
            description_placeholders={
                "found": str(len(self._probes or [])),
                "reason": self._listen_note,
            },
        )

    async def async_step_meater_probe_family(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Ask which probe a heard address is when its model was never advertised.

        A probe announces its name and service UUID in the scan response and its manufacturer
        data in the primary packet. A Bluetooth proxy forwards the second and can drop the
        first, which leaves the address known and the model unknown — the one case where a
        single question is better than a refusal.
        """
        errors: dict[str, str] = {}
        probe = self._pending_probe
        if probe is None:
            return await self.async_step_meater_probe()

        chosen_input = {**(self._pending_input or {}), **(user_input or {})}
        if user_input is not None:
            try:
                chosen = meater_setup.family_probe(
                    probe["address"],
                    user_input.get(CONF_PROBE_FAMILY, ""),
                    probe.get("name"),
                    probe.get("rssi"),
                )
            except ValueError:
                errors[CONF_PROBE_FAMILY] = "unknown"
            else:
                errors.update(await self._async_write_probe_address(chosen, chosen_input))
                if not errors:
                    self._pending_probe = None
                    self._pending_input = {}
                    return await self.async_step_meater_esp32_flash()

        return self.async_show_form(
            step_id="meater_probe_family",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_PROBE_FAMILY, default=meater_setup.FAMILY_PRO
                    ): vol.In(meater_setup.FAMILY_CHOICE_LABELS),
                    vol.Optional(
                        CONF_WRITE_SECRETS,
                        default=chosen_input.get(CONF_WRITE_SECRETS, True),
                    ): bool,
                    vol.Optional(
                        CONF_SECRETS_PATH,
                        default=chosen_input.get(CONF_SECRETS_PATH)
                        or meater_setup.default_secrets_path(self.hass.config.config_dir),
                    ): str,
                }
            ),
            errors=errors,
            description_placeholders={
                "address": probe["address"],
                "rssi": (
                    f"{probe['rssi']} dBm"
                    if probe.get("rssi") is not None
                    else "signal not reported"
                ),
            },
        )

    async def _async_write_probe_address(
        self, probe: dict[str, Any], user_input: dict[str, Any]
    ) -> dict[str, str]:
        """Put the chosen address where the ESPHome build reads it, or say why not."""
        self._probe_address = probe["address"]
        self._probe_family = probe["family"]
        self._probe_label = probe["label"]
        if not user_input.get(CONF_WRITE_SECRETS, True):
            self._probe_summary = self._summarise_probe(probe, written=False)
            return {}

        path = (user_input.get(CONF_SECRETS_PATH) or "").strip() or (
            meater_setup.default_secrets_path(self.hass.config.config_dir)
        )
        try:
            existing = await self.hass.async_add_executor_job(
                meater_setup.read_secrets_text, path
            )
            # A household buys probes over time: a second probe of the same family takes the
            # next numbered key instead of overwriting the line the first one is flashed with.
            key = meater_setup.next_secrets_key(probe["family"], existing, probe["address"])
            self._secrets_key = key
            self._probe_slot = meater_setup.secrets_key_slot(key)
            self._secrets_result = await self.hass.async_add_executor_job(
                meater_setup.write_secrets_file,
                path,
                key,
                probe["address"],
            )
        except (OSError, ValueError) as err:
            _LOGGER.warning(
                "Could not write %s to %s: %s", probe["secrets_key"], path, err
            )
            return {CONF_SECRETS_PATH: "secrets_write_failed"}
        self._probe_summary = self._summarise_probe(probe, written=True)
        return {}

    async def async_step_meater_probe_done(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Show what was written, then create the entry without a sensor form.

        The probe's sensors cannot be picked before the ESP32 that reads it is flashed, so the
        entry names the entities the bundled file creates for the family it heard. Nothing in
        the flow then needs an entity that does not exist yet.
        """
        if user_input is not None:
            return await self._async_create_meater_entry()

        summary = self._probe_summary
        slot = 1 if self._probe_family == meater_setup.FAMILY_PRESENTER else self._probe_slot
        board = meater_setup.BOARD_NAME_BY_FAMILY.get(self._probe_family, "meater")
        if self._probe_family == meater_setup.FAMILY_PRESENTER:
            board = meater_setup.board_name_for_presenter(self._presenter_device)
        entities = meater_setup.expected_entities(self._probe_family, slot, board)
        if self._presenter_entities.get(CONF_TEMPERATURE_SENSOR):
            summary += (
                f" The entry reads {self._presenter_entities[CONF_TEMPERATURE_SENSOR]}"
                f" and {self._presenter_entities.get(CONF_AMBIENT_SENSOR) or 'no ambient sensor'}."
            )
        elif entities:
            summary += (
                f" The entry will read {entities['temperature_sensor']}, "
                f"{entities['ambient_sensor']} and {entities['battery_sensor']} — what "
                f"{board} creates when flashed. "
                "If your ESPHome board has another name, pick the entities in Configure."
            )
        elif self._probe_slot > 1 and self._probe_family:
            summary += (
                f" This is probe {self._probe_slot} of this family; the shipped files hold two "
                "probes per board. Put a third on its own board and pick its entities in "
                "Configure."
            )

        return self.async_show_form(
            step_id="meater_probe_done",
            data_schema=vol.Schema({}),
            description_placeholders={"summary": summary},
        )

    async def async_step_meater_esp32_flash(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Ask which MEATER product the app should see, and say what to flash.

        The address is already in secrets.yaml at this point. Two things a user cannot guess are
        stated here: the three presenter files differ only in the product the app is shown, never in
        what the board reads, and the block takes a single BLE client, so the phone pairs with the
        board from now on.
        """
        if user_input is not None:
            # From here the board is what the app talks to, so the entities are the presenter's.
            self._probe_family = meater_setup.FAMILY_PRESENTER
            self._presenter_device = (
                user_input.get(CONF_PRESENTER_DEVICE) or self._presenter_device
            )
            return await self.async_step_meater_presenter_entities()

        yaml_file = meater_setup.presenter_file(self._presenter_device)
        board = meater_setup.board_name_for_presenter(self._presenter_device)
        entities = meater_setup.expected_entities(meater_setup.FAMILY_PRESENTER, 1, board)
        return self.async_show_form(
            step_id="meater_esp32_flash",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_PRESENTER_DEVICE, default=self._presenter_device
                    ): vol.In(meater_setup.PRESENTER_DEVICE_LABELS),
                }
            ),
            description_placeholders={
                "yaml_file": yaml_file,
                "secrets_key": self._secrets_key
                or meater_setup.SECRETS_KEY_BY_FAMILY[meater_setup.FAMILY_PRESENTER],
                "address": self._probe_address or "the address you chose",
                "temperature_sensor": entities.get("temperature_sensor", ""),
                "ambient_sensor": entities.get("ambient_sensor", ""),
                "battery_sensor": entities.get("battery_sensor", ""),
            },
        )

    async def async_step_meater_presenter_entities(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Point the entry at the sensors the flashed board actually created.

        The bundled file fixes the board name and the sensor names, but Home Assistant's entity
        ids follow from both, and a renamed board lands somewhere else entirely. An entry that
        names a sensor which does not exist reads nothing and never appears in the cook screen,
        so the ids are resolved here against the running instance instead of assumed.
        """
        errors: dict[str, str] = {}
        candidates = meater_setup.entity_candidates(
            meater_setup.FAMILY_PRESENTER,
            1,
            meater_setup.board_name_for_presenter(self._presenter_device),
        )
        found = self._first_existing_entity(candidates)

        if user_input is not None:
            temperature_sensor = (user_input.get(CONF_TEMPERATURE_SENSOR) or "").strip()
            if not temperature_sensor or self.hass.states.get(temperature_sensor) is None:
                errors[CONF_TEMPERATURE_SENSOR] = "sensor_not_found"
            else:
                self._presenter_entities = {
                    CONF_TEMPERATURE_SENSOR: temperature_sensor,
                    CONF_AMBIENT_SENSOR: (user_input.get(CONF_AMBIENT_SENSOR) or "").strip(),
                    CONF_BATTERY_SENSOR: (user_input.get(CONF_BATTERY_SENSOR) or "").strip(),
                }
                return await self.async_step_meater_probe_done()

        schema: dict[Any, Any] = {}
        # Only prefill what exists: an empty default is not an entity id, and a prefilled wrong
        # one is what the user would have to notice.
        if CONF_TEMPERATURE_SENSOR in found:
            schema[vol.Required(CONF_TEMPERATURE_SENSOR, default=found[CONF_TEMPERATURE_SENSOR])] = (
                selector.EntitySelector(selector.EntitySelectorConfig(domain="sensor"))
            )
        else:
            schema[vol.Required(CONF_TEMPERATURE_SENSOR)] = selector.EntitySelector(
                selector.EntitySelectorConfig(domain="sensor")
            )
        for key in (CONF_AMBIENT_SENSOR, CONF_BATTERY_SENSOR):
            selector_field = selector.EntitySelector(
                selector.EntitySelectorConfig(domain="sensor")
            )
            if key in found:
                schema[vol.Optional(key, default=found[key])] = selector_field
            else:
                schema[vol.Optional(key)] = selector_field

        return self.async_show_form(
            step_id="meater_presenter_entities",
            data_schema=vol.Schema(schema),
            errors=errors,
            description_placeholders={
                "hint": (
                    "Pick the sensors the board created. They are prefilled when their ids look "
                    "like the bundled file's; a renamed board publishes different ones, and an "
                    "entry that points at a sensor which does not exist stays empty in the cook "
                    "screen, so this is asked rather than assumed."
                )
            },
        )

    # What the bundled file calls each sensor, lower-case: the only part of the naming the flow can
    # rely on, because the ids depend on which board and which name the instance saw first.
    PRESENTER_SENSOR_NAMES: dict[str, str] = {
        "meater tip temperature": CONF_TEMPERATURE_SENSOR,
        "meater ambient temperature": CONF_AMBIENT_SENSOR,
        "meater battery level": CONF_BATTERY_SENSOR,
    }

    def _first_existing_entity(self, candidates: dict[str, list[str]]) -> dict[str, str]:
        """Find each sensor by its id, else by the name the board gives it.

        Two situations produce ids the file cannot predict. A board that already existed keeps the
        entity ids it was first given when the new firmware takes it over — the owner's board was a
        plain reader and its sensors are still `sensor.bt_proxy_meater_*` under the presenter's
        device — and a renamed board slugs its own way. The sensor *names* are fixed by the file, so
        they are the fallback; whatever is found is shown prefilled for the user to confirm.
        """
        resolved: dict[str, str] = {}
        for role, entity_ids in candidates.items():
            for entity_id in entity_ids:
                if self.hass.states.get(entity_id) is not None:
                    resolved[role] = entity_id
                    break
        for state in self.hass.states.async_all("sensor"):
            friendly = (state.attributes.get("friendly_name") or "").lower()
            for name, role in self.PRESENTER_SENSOR_NAMES.items():
                if role not in resolved and friendly.endswith(name):
                    resolved[role] = state.entity_id
        return resolved

    async def _async_create_meater_entry(self) -> config_entries.ConfigFlowResult:
        """Create the MEATER entry with the entities its firmware file will create."""
        # The presenter is one board per probe with no " 2" suffixes: a second probe is a second
        # board with its own name, not a second slot in the bundled file.
        slot = 1 if self._probe_family == meater_setup.FAMILY_PRESENTER else self._probe_slot
        # What the user confirmed beats what the file's names suggest: only the running instance
        # knows how it slugged them.
        board = meater_setup.BOARD_NAME_BY_FAMILY.get(self._probe_family, "meater")
        if self._probe_family == meater_setup.FAMILY_PRESENTER:
            board = meater_setup.board_name_for_presenter(self._presenter_device)
        entities = dict(self._presenter_entities) or meater_setup.expected_entities(
            self._probe_family, slot, board
        )
        if entities:
            qualifier = board
        else:
            qualifier = self._secrets_key or self._probe_address or "probe"
        data = {
            **entities,
            CONF_TEMPERATURE_UNIT: TEMP_CELSIUS,
            CONF_AUTO_SHUTOFF: True,
            CONF_AUTO_START: False,
            CONF_PERSISTENT_NOTIFICATIONS: True,
        }
        # Only a presenter entry has a presenter file; the reader families have no such choice.
        if self._probe_family == meater_setup.FAMILY_PRESENTER:
            data[CONF_PRESENTER_DEVICE] = self._presenter_device
        self._config_data.update(data)
        await self.async_set_unique_id(f"kce_{self._probe_address or self.flow_id}")
        self._abort_if_unique_id_configured()
        return self.async_create_entry(
            title=f"{self._probe_label or 'MEATER probe'} ({qualifier})",
            data=self._config_data,
        )

    async def _async_hear_probes(self) -> None:
        """Listen to BLE advertisements for a few seconds, without connecting."""
        self._probes = []
        try:
            from homeassistant.components import bluetooth
        except ImportError:
            self._listen_note = (
                "Home Assistant's Bluetooth integration is not available, so the probe could "
                "not be heard. Add a Bluetooth adapter or an ESPHome bluetooth_proxy and try "
                "again."
            )
            return

        heard: dict[str, dict[str, Any]] = {}

        @callback
        def _heard(service_info, change) -> None:
            meater_setup.merge_advertisement(
                heard,
                service_info.address,
                service_info.name,
                [str(uuid) for uuid in service_info.service_uuids or ()],
                [int(company) for company in (service_info.manufacturer_data or {})],
                service_info.rssi,
                list(service_info.service_data or {}),
            )

        matcher = bluetooth.BluetoothCallbackMatcher(
            service_uuids=[
                meater_setup.MEATER_PLUS_SERVICE,
                meater_setup.MEATER_PRO_SERVICE,
                meater_setup.MEATER_DOCK_SERVICE,
            ],
            manufacturer_id=meater_setup.APPTION_LABS_MANUFACTURER_ID,
        )
        try:
            unregister = bluetooth.async_register_callback(
                self.hass, _heard, matcher, bluetooth.BluetoothScanningMode.ACTIVE
            )
        except Exception as err:  # noqa: BLE001 - Bluetooth trouble must not break setup
            _LOGGER.warning("Bluetooth is not available for probe discovery: %s", err)
            self._listen_note = (
                f"Bluetooth could not be used ({err}). Add a Bluetooth adapter or an ESPHome "
                "bluetooth_proxy and try again."
            )
            return

        try:
            await asyncio.sleep(PROBE_LISTEN_SECONDS)
        finally:
            unregister()

        self._probes = meater_setup.describe_probes(heard)
        if not self._probes:
            self._listen_note = (
                "Nothing was heard. The probe must be out of its charger, and a Bluetooth "
                "adapter or an ESPHome bluetooth_proxy must be online and in range."
            )
        else:
            self._listen_note = (
                "Pick the probe to configure; its address is written to secrets.yaml."
            )

    def _summarise_probe(self, probe: dict[str, Any], written: bool) -> str:
        """One sentence for the confirmation step."""
        if not written or not self._secrets_result:
            return (
                f"Found {probe['label']} at {probe['address']} and did not write it. "
                f"Set {self._secrets_key or probe['secrets_key']} in secrets.yaml and flash "
                f"{meater_setup.presenter_file(self._presenter_device)}."
            )
        result = self._secrets_result
        if not result.get("changed"):
            return (
                f"{result['key']} in {result['path']} already held {probe['address']} — nothing "
                f"changed. Next: ESPHome → "
                f"{meater_setup.presenter_file(self._presenter_device)} → Install."
            )
        backup = f" Previous file kept as {result['backup']}." if result.get("backup") else ""
        return (
            f"Wrote {result['key']}: {probe['address']} to {result['path']}.{backup} "
            f"Next: ESPHome → "
            f"{meater_setup.presenter_file(self._presenter_device)} → Install."
        )

    async def async_step_ninja_combi(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Ninja Combi appliance."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Merge with saved data
            self._config_data.update(user_input)
            
            # Add default features to config so predefined appliances look like custom appliances
            if CONF_FEATURES not in self._config_data:
                self._config_data[CONF_FEATURES] = dict(APPLIANCE_DEFAULT_FEATURES.get(APPLIANCE_TYPE_NINJA_COMBI, {}))
            
            # Create unique ID
            name = user_input.get(CONF_APPLIANCE_NAME, "Ninja Combi")
            await self.async_set_unique_id(f"kce_ninja_combi_{name.lower().replace(' ', '_')}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=name,
                data=self._config_data,
            )

        # Show Ninja Combi configuration form
        return self.async_show_form(
            step_id="ninja_combi",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_NAME, default="Ninja Combi"): str,
                    vol.Optional(CONF_POWER_OUTLET, default=""): str,
                    vol.Optional(CONF_START_BUTTON, default=""): str,
                }
            ),
            errors=errors,
        )

    async def async_step_multifry(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure MultiFry appliance."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Merge with saved data
            self._config_data.update(user_input)
            
            # Add default features to config so predefined appliances look like custom appliances
            if CONF_FEATURES not in self._config_data:
                self._config_data[CONF_FEATURES] = dict(APPLIANCE_DEFAULT_FEATURES.get(APPLIANCE_TYPE_MULTIFRY, {}))
            
            # Create unique ID
            name = user_input.get(CONF_APPLIANCE_NAME, "MultiFry")
            await self.async_set_unique_id(f"kce_multifry_{name.lower().replace(' ', '_')}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=name,
                data=self._config_data,
            )

        # Show MultiFry configuration form
        return self.async_show_form(
            step_id="multifry",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_NAME, default="MultiFry"): str,
                    vol.Required(CONF_MULTIFRY_BOWL_TYPE, default="nonstick_paddle"): vol.In(
                        {
                            "nonstick_paddle": "Non-stick with Paddle (J)",
                            "nonstick_flat": "Non-stick Flat Bottom (Z)"
                        }
                    ),
                    vol.Optional(CONF_POWER_OUTLET, default=""): str,
                    vol.Optional(CONF_START_BUTTON, default=""): str,
                }
            ),
            errors=errors,
        )

    async def async_step_standard_oven(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure standard oven appliance."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Merge with saved data
            self._config_data.update(user_input)
            
            # Add default features to config so predefined appliances look like custom appliances
            # Filter features based on convection/grill capabilities
            if CONF_FEATURES not in self._config_data:
                default_features = APPLIANCE_DEFAULT_FEATURES.get(APPLIANCE_TYPE_STANDARD_OVEN, {})
                features = {}
                has_convection = user_input.get(CONF_HAS_CONVECTION, False)
                has_grill = user_input.get(CONF_HAS_GRILL, False)
                
                for feature_name, feature_type in default_features.items():
                    # Only include convection if has_convection
                    if feature_name == "convection" and not has_convection:
                        continue
                    # Only include grill if has_grill
                    if feature_name == "grill" and not has_grill:
                        continue
                    features[feature_name] = feature_type
                
                self._config_data[CONF_FEATURES] = features
            
            # Create unique ID
            name = user_input.get(CONF_APPLIANCE_NAME, "Oven")
            await self.async_set_unique_id(f"kce_oven_{name.lower().replace(' ', '_')}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=name,
                data=self._config_data,
            )

        # Show oven configuration form
        return self.async_show_form(
            step_id="standard_oven",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_NAME, default="Standard Oven"): str,
                    vol.Optional(CONF_HAS_CONVECTION, default=False): bool,
                    vol.Optional(CONF_HAS_GRILL, default=False): bool,
                    vol.Optional(CONF_POWER_OUTLET, default=""): str,
                }
            ),
            errors=errors,
        )

    async def async_step_stovetop(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure stovetop appliance."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Merge with saved data
            self._config_data.update(user_input)
            
            # Add default features to config so predefined appliances look like custom appliances
            if CONF_FEATURES not in self._config_data:
                self._config_data[CONF_FEATURES] = dict(APPLIANCE_DEFAULT_FEATURES.get(APPLIANCE_TYPE_STOVETOP, {}))
            
            # Create unique ID
            name = user_input.get(CONF_APPLIANCE_NAME, "Stovetop")
            await self.async_set_unique_id(f"kce_stovetop_{name.lower().replace(' ', '_')}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=name,
                data=self._config_data,
            )

        # Show stovetop configuration form
        return self.async_show_form(
            step_id="stovetop",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_NAME, default="Stovetop"): str,
                    vol.Required(CONF_STOVE_TYPE, default="gas"): vol.In(
                        {
                            "gas": "Gas",
                            "electric_coil": "Electric Coil",
                            "electric_smoothtop": "Electric Smoothtop",
                            "induction": "Induction",
                        }
                    ),
                    vol.Required(CONF_NUM_BURNERS, default=4): vol.In([1, 2, 3, 4, 5, 6]),
                }
            ),
            errors=errors,
        )

    async def async_step_microwave(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure microwave oven appliance."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Merge with saved data
            self._config_data.update(user_input)
            
            # Add default features to config so predefined appliances look like custom appliances
            # Filter features based on sensor/convection capabilities
            if CONF_FEATURES not in self._config_data:
                default_features = APPLIANCE_DEFAULT_FEATURES.get(APPLIANCE_TYPE_MICROWAVE, {})
                features = {}
                has_sensor = user_input.get(CONF_HAS_SENSOR_COOK, False)
                has_convection = user_input.get(CONF_HAS_CONVECTION, False)
                
                for feature_name, feature_type in default_features.items():
                    # Only include sensor_cook if has_sensor
                    if feature_name == "sensor_cook" and not has_sensor:
                        continue
                    # Only include convection features if has_convection
                    if feature_name in ["convection_microwave", "bake"] and not has_convection:
                        continue
                    features[feature_name] = feature_type
                
                self._config_data[CONF_FEATURES] = features
            
            # Create unique ID
            name = user_input.get(CONF_APPLIANCE_NAME, "Microwave")
            await self.async_set_unique_id(f"kce_microwave_{name.lower().replace(' ', '_')}")
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title=name,
                data=self._config_data,
            )

        # Show microwave configuration form
        return self.async_show_form(
            step_id="microwave",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_APPLIANCE_NAME, default="Microwave"): str,
                    vol.Required(CONF_MICROWAVE_WATTAGE, default=1000): vol.In(
                        [600, 700, 800, 900, 1000, 1100, 1200, 1500]
                    ),
                    vol.Optional(CONF_HAS_SENSOR_COOK, default=False): bool,
                    vol.Optional(CONF_HAS_CONVECTION, default=False): bool,
                    vol.Optional(CONF_POWER_OUTLET, default=""): str,
                }
            ),
            errors=errors,
        )

    async def async_step_custom(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure custom appliance with per-feature type selection."""
        errors: dict[str, str] = {}

        if user_input is not None:
            # Extract appliance name and power outlet
            name = user_input.get(CONF_APPLIANCE_NAME, "Custom Appliance")
            power_outlet = user_input.get(CONF_POWER_OUTLET, "")
            
            # Build features dictionary from user input
            # Format: {"feature_name": "standard"|"modified"|"special"}
            features = {}
            
            # Scan all features from catalog
            for feature_name in FEATURE_CATALOG.keys():
                feature_key = f"feat_{feature_name}"
                feature_value = user_input.get(feature_key, "disabled")
                if feature_value != "disabled":
                    features[feature_name] = feature_value
            
            # Validate that at least one feature is selected
            if not features:
                errors["base"] = "no_features_selected"
            else:
                # Store in config_data
                # Notes are managed in the panel UI, not config flow
                self._config_data.update({
                    CONF_APPLIANCE_NAME: name,
                    CONF_POWER_OUTLET: power_outlet,
                    CONF_FEATURES: features,
                    CONF_FEATURE_NOTES: {},
                    CONF_APPLIANCE_TYPE: APPLIANCE_TYPE_CUSTOM,
                })
                
                # Create unique ID
                await self.async_set_unique_id(f"kce_custom_{name.lower().replace(' ', '_')}")
                self._abort_if_unique_id_configured()

                return self.async_create_entry(
                    title=name,
                    data=self._config_data,
                )

        # Build dynamic form schema with all features from catalog
        schema_dict = {
            vol.Required(CONF_APPLIANCE_NAME, default="Custom Appliance"): str,
            vol.Optional(CONF_POWER_OUTLET, default=""): str,
        }
        
        # Add section for each feature from catalog
        # Sort features alphabetically for better UX
        sorted_features = sorted(FEATURE_CATALOG.items(), key=lambda x: x[1].display_name)
        
        for feature_name, feature_def in sorted_features:
            # Single dropdown per feature - combines enabled/disabled with type selection
            readable_key = feature_def.display_name.replace("/", " or ").replace("  ", " ")
            schema_dict[vol.Required(
                f"feat_{feature_name}",
                default="disabled"
            )] = selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=[
                        selector.SelectOptionDict(value="disabled", label=f"❌ {readable_key}: Disabled"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_STANDARD, label=f"✓ {readable_key}: Standard"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_MODIFIED, label=f"✓ {readable_key}: Modified"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_SPECIAL, label=f"✓ {readable_key}: Special"),
                    ],
                    mode=selector.SelectSelectorMode.DROPDOWN
                )
            )
        
        return self.async_show_form(
            step_id="custom",
            data_schema=vol.Schema(schema_dict),
            errors=errors,
            description_placeholders={
                "info": (
                    "Configure custom appliance by selecting features.\n\n"
                    "For each feature, select how your appliance implements it:\n"
                    "  Standard: Works like traditional method\n"
                    "  Modified: Has modifications\n"
                    "  Special: Needs appliance-specific recipes\n\n"
                    "You can add modification notes in the panel after setup."
                )
            },
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        """Get the options flow for this handler."""
        return KitchenCookingEngineOptionsFlow()


class KitchenCookingEngineOptionsFlow(config_entries.OptionsFlow):
    """Handle options flow for Kitchen Cooking Engine."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Manage the options - route to appliance-specific step."""
        appliance_type = self.config_entry.data.get(CONF_APPLIANCE_TYPE, APPLIANCE_TYPE_MEATER_PLUS)
        
        # Route to appliance-specific step methods
        # Each method calls the unified logic but uses its own step_id
        if appliance_type == APPLIANCE_TYPE_MEATER_PLUS:
            return await self.async_step_meater_plus(user_input)
        elif appliance_type == APPLIANCE_TYPE_NINJA_COMBI:
            return await self.async_step_ninja_combi(user_input)
        elif appliance_type == APPLIANCE_TYPE_MULTIFRY:
            return await self.async_step_multifry(user_input)
        elif appliance_type == APPLIANCE_TYPE_STANDARD_OVEN:
            return await self.async_step_standard_oven(user_input)
        elif appliance_type == APPLIANCE_TYPE_STOVETOP:
            return await self.async_step_stovetop(user_input)
        elif appliance_type == APPLIANCE_TYPE_MICROWAVE:
            return await self.async_step_microwave(user_input)
        elif appliance_type == APPLIANCE_TYPE_CUSTOM:
            return await self.async_step_custom(user_input)
        else:
            # Fallback
            return await self.async_step_meater_plus(user_input)

    async def async_step_meater_plus(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure MEATER+ options."""
        if user_input is not None:
            # Update the config entry with new data
            self.hass.config_entries.async_update_entry(
                self.config_entry,
                data={**self.config_entry.data, **user_input},
            )
            return self.async_create_entry(title="", data={})

        # Pre-fill with existing values
        current_data = self.config_entry.data

        return self.async_show_form(
            step_id="meater_plus",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_TEMPERATURE_SENSOR,
                        default=current_data.get(CONF_TEMPERATURE_SENSOR, ""),
                    ): str,
                    vol.Optional(
                        CONF_AMBIENT_SENSOR,
                        default=current_data.get(CONF_AMBIENT_SENSOR, ""),
                    ): str,
                    vol.Optional(
                        CONF_BATTERY_SENSOR,
                        default=current_data.get(CONF_BATTERY_SENSOR, ""),
                    ): str,
                    vol.Optional(
                        CONF_INDICATOR_LIGHT,
                        default=current_data.get(CONF_INDICATOR_LIGHT, ""),
                    ): str,
                    vol.Optional(
                        CONF_NOTIFY_SERVICE,
                        default=current_data.get(CONF_NOTIFY_SERVICE, ""),
                    ): str,
                    vol.Optional(
                        CONF_TTS_ENTITY,
                        default=current_data.get(CONF_TTS_ENTITY, ""),
                    ): str,
                    vol.Optional(
                        CONF_MEDIA_PLAYER,
                        default=current_data.get(CONF_MEDIA_PLAYER, ""),
                    ): str,
                    vol.Optional(
                        CONF_PERSISTENT_NOTIFICATIONS,
                        default=current_data.get(CONF_PERSISTENT_NOTIFICATIONS, True),
                    ): bool,
                    vol.Required(
                        CONF_TEMPERATURE_UNIT,
                        default=current_data.get(CONF_TEMPERATURE_UNIT, TEMP_CELSIUS),
                    ): vol.In([TEMP_CELSIUS, TEMP_FAHRENHEIT]),
                }
            ),
            description_placeholders={
                "notify_hint": "e.g., mobile_app_your_phone"
            },
        )


    async def _handle_appliance_features(
        self, user_input: dict[str, Any] | None, appliance_type: str
    ) -> config_entries.ConfigFlowResult:
        """Unified feature handling for all non-probe appliances.
        
        This is the actual implementation that all appliance-specific steps call.
        Each appliance type has its own async_step_X method that calls this with
        the appropriate appliance_type and step_id.
        """
        current_data = self.config_entry.data
        
        if user_input is not None:
            # Extract common fields
            name = user_input.get(CONF_APPLIANCE_NAME, current_data.get(CONF_APPLIANCE_NAME, ""))
            power_outlet = user_input.get(CONF_POWER_OUTLET, "")
            start_button = user_input.get(CONF_START_BUTTON, "")
            
            # Extract appliance-specific fields
            bowl_type = user_input.get(CONF_MULTIFRY_BOWL_TYPE)
            has_convection = user_input.get(CONF_HAS_CONVECTION, False)
            has_grill = user_input.get(CONF_HAS_GRILL, False)
            has_sensor = user_input.get(CONF_HAS_SENSOR_COOK, False)
            
            # Build features dictionary
            features = {}
            
            # Get the list of features to process
            if appliance_type == APPLIANCE_TYPE_CUSTOM:
                all_features = FEATURE_CATALOG.keys()
            else:
                default_features = APPLIANCE_DEFAULT_FEATURES.get(appliance_type, {})
                all_features = default_features.keys()
            
            for feature_name in all_features:
                feature_key = f"feat_{feature_name}"
                feature_value = user_input.get(feature_key, "disabled")
                if feature_value != "disabled":
                    features[feature_name] = feature_value
            
            # Build updated data (without notes yet)
            updated_data = {
                **current_data,
                CONF_APPLIANCE_NAME: name,
                CONF_FEATURES: features,
            }
            
            if power_outlet:
                updated_data[CONF_POWER_OUTLET] = power_outlet
            if start_button:
                updated_data[CONF_START_BUTTON] = start_button
            if bowl_type:
                updated_data[CONF_MULTIFRY_BOWL_TYPE] = bowl_type
            if appliance_type == APPLIANCE_TYPE_STANDARD_OVEN:
                updated_data[CONF_HAS_CONVECTION] = has_convection
                updated_data[CONF_HAS_GRILL] = has_grill
            if appliance_type == APPLIANCE_TYPE_MICROWAVE:
                updated_data[CONF_HAS_SENSOR_COOK] = has_sensor
                updated_data[CONF_HAS_CONVECTION] = has_convection
            
            # Preserve existing feature notes (notes are managed in the panel UI)
            existing_notes = current_data.get(CONF_FEATURE_NOTES, {})
            # Only keep notes for features that are still modified/special
            preserved_notes = {
                fname: existing_notes[fname]
                for fname in existing_notes
                if fname in features and features[fname] in (FEATURE_TYPE_MODIFIED, FEATURE_TYPE_SPECIAL)
            }
            updated_data[CONF_FEATURE_NOTES] = preserved_notes
            
            self.hass.config_entries.async_update_entry(
                self.config_entry,
                data=updated_data,
            )
            return self.async_create_entry(title="", data={})

        # Build schema dynamically based on appliance type
        schema_dict = {}
        
        # Common fields for all appliances
        schema_dict[vol.Required(
            CONF_APPLIANCE_NAME,
            default=current_data.get(CONF_APPLIANCE_NAME, "")
        )] = str
        
        schema_dict[vol.Optional(
            CONF_POWER_OUTLET,
            default=current_data.get(CONF_POWER_OUTLET, "")
        )] = str
        
        # Appliance-specific fields
        if appliance_type == APPLIANCE_TYPE_MULTIFRY:
            schema_dict[vol.Optional(
                CONF_MULTIFRY_BOWL_TYPE,
                default=current_data.get(CONF_MULTIFRY_BOWL_TYPE, "nonstick_paddle")
            )] = vol.In(["nonstick_paddle", "ceramic"])
            
        elif appliance_type == APPLIANCE_TYPE_STANDARD_OVEN:
            schema_dict[vol.Optional(
                CONF_HAS_CONVECTION,
                default=current_data.get(CONF_HAS_CONVECTION, False)
            )] = bool
            schema_dict[vol.Optional(
                CONF_HAS_GRILL,
                default=current_data.get(CONF_HAS_GRILL, False)
            )] = bool
            
        elif appliance_type == APPLIANCE_TYPE_MICROWAVE:
            schema_dict[vol.Optional(
                CONF_HAS_SENSOR_COOK,
                default=current_data.get(CONF_HAS_SENSOR_COOK, False)
            )] = bool
            schema_dict[vol.Optional(
                CONF_HAS_CONVECTION,
                default=current_data.get(CONF_HAS_CONVECTION, False)
            )] = bool
        
        # Add feature editing fields
        current_features = current_data.get(CONF_FEATURES, {})
        
        # Get features to show based on appliance type
        if appliance_type == APPLIANCE_TYPE_CUSTOM:
            features_to_show = {
                feature_name: FEATURE_TYPE_STANDARD
                for feature_name in FEATURE_CATALOG.keys()
            }
        else:
            default_features = APPLIANCE_DEFAULT_FEATURES.get(appliance_type, {})
            features_to_show = dict(default_features)
            
            # Filter features based on configuration for predefined appliances
            if appliance_type == APPLIANCE_TYPE_STANDARD_OVEN:
                if not current_data.get(CONF_HAS_CONVECTION, False):
                    features_to_show.pop("convection", None)
                if not current_data.get(CONF_HAS_GRILL, False):
                    features_to_show.pop("grill", None)
            elif appliance_type == APPLIANCE_TYPE_MICROWAVE:
                if not current_data.get(CONF_HAS_SENSOR_COOK, False):
                    features_to_show.pop("sensor_cook", None)
                if not current_data.get(CONF_HAS_CONVECTION, False):
                    features_to_show.pop("convection_microwave", None)
                    features_to_show.pop("bake", None)
        
        # Sort and add feature fields (no notes - managed in the panel UI)
        for feature_name, default_type in sorted(features_to_show.items()):
            current_type = current_features.get(feature_name, default_type)
            is_enabled = feature_name in current_features
            default_value = current_type if is_enabled else "disabled"
            
            feature_def = FEATURE_CATALOG.get(feature_name)
            readable_key = feature_def.display_name.replace("/", " or ") if feature_def else feature_name
            
            schema_dict[vol.Required(
                f"feat_{feature_name}",
                default=default_value
            )] = selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=[
                        selector.SelectOptionDict(value="disabled", label=f"❌ {readable_key}: Disabled"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_STANDARD, label=f"✓ {readable_key}: Standard"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_MODIFIED, label=f"✓ {readable_key}: Modified"),
                        selector.SelectOptionDict(value=FEATURE_TYPE_SPECIAL, label=f"✓ {readable_key}: Special"),
                    ],
                    mode=selector.SelectSelectorMode.DROPDOWN
                )
            )

        # Use appliance-specific step_id to avoid config flow conflicts
        return self.async_show_form(
            step_id=appliance_type,
            data_schema=vol.Schema(schema_dict),
            description_placeholders={
                "info": (
                    f"Configure {appliance_type.replace('_', ' ').title()} features.\n\n"
                    "For each feature, select how your appliance implements it:\n"
                    "  Standard: Works like traditional method\n"
                    "  Modified: Has modifications\n"
                    "  Special: Needs appliance-specific recipes\n\n"
                    "You can add modification notes in the panel."
                )
            },
        )

    # Individual step methods for each appliance type
    # All call the unified _handle_appliance_features with their specific type
    
    async def async_step_ninja_combi(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Ninja Combi options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_NINJA_COMBI)

    async def async_step_multifry(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure MultiFry options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_MULTIFRY)

    async def async_step_standard_oven(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Standard Oven options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_STANDARD_OVEN)

    async def async_step_stovetop(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Stovetop options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_STOVETOP)

    async def async_step_microwave(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Microwave options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_MICROWAVE)

    async def async_step_custom(
        self, user_input: dict[str, Any] | None = None
    ) -> config_entries.ConfigFlowResult:
        """Configure Custom Appliance options."""
        return await self._handle_appliance_features(user_input, APPLIANCE_TYPE_CUSTOM)

