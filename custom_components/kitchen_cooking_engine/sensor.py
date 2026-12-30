"""Sensor platform for Kitchen Cooking Engine.

Last Updated: 14 Jan 2026, 00:00 CET
Last Change: v0.3.2.5 - Settings icon on appliances + feature grouping by type
"""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Any
from collections import deque

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event, async_track_time_interval
from homeassistant.helpers.restore_state import ExtraStoredData, RestoreEntity
from homeassistant.util import dt as dt_util

from .const import (
    APPROACHING_THRESHOLD_C,
    ATTR_AMBIENT_TEMP,
    ATTR_BATTERY_LEVEL,
    ATTR_COOKING_METHOD,
    ATTR_CURRENT_TEMP,
    ATTR_CUT,
    ATTR_CUT_DISPLAY,
    ATTR_DONENESS,
    ATTR_ETA_MINUTES,
    ATTR_MAX_TEMP_C,
    ATTR_MAX_TEMP_F,
    ATTR_MIN_TEMP_C,
    ATTR_MIN_TEMP_F,
    ATTR_NOTES,
    ATTR_PROGRESS,
    ATTR_PROTEIN,
    ATTR_REST_TIME_MINUTES,
    ATTR_REST_TIME_REMAINING,
    ATTR_REST_START,
    ATTR_SESSION_START,
    ATTR_TARGET_TEMP_C,
    ATTR_TARGET_TEMP_F,
    ATTR_TEMP_HISTORY,
    ATTR_USDA_SAFE,
    ATTR_ACTIVE_APPLIANCES,
    ATTR_PRIMARY_APPLIANCE,
    ATTR_SECONDARY_APPLIANCES,
    ATTR_MULTI_COOK_SESSION_ID,
    CONF_AMBIENT_SENSOR,
    CONF_AUTO_SHUTOFF,
    CONF_AUTO_START,
    CONF_BATTERY_SENSOR,
    CONF_INDICATOR_LIGHT,
    CONF_MEDIA_PLAYER,
    CONF_NOTIFY_SERVICE,
    CONF_PERSISTENT_NOTIFICATIONS,
    CONF_POWER_OUTLET,
    CONF_START_BUTTON,
    CONF_TEMPERATURE_SENSOR,
    CONF_TEMPERATURE_UNIT,
    CONF_TTS_ENTITY,
    DOMAIN,
    EVENT_APPROACHING_TARGET,
    EVENT_COOK_STARTED,
    EVENT_COOK_STOPPED,
    EVENT_ETA_CHANGED,
    EVENT_FIVE_MINUTES_REMAINING,
    EVENT_GOAL_REACHED,
    EVENT_REST_COMPLETE,
    EVENT_REST_START,
    FIVE_MIN_REMAINING_THRESHOLD,
    MINUTES_PER_DEGREE_C,
    PROGRESS_START_OFFSET_C,
    STATE_APPROACHING,
    STATE_COMPLETE,
    STATE_COOKING,
    STATE_GOAL_REACHED,
    STATE_IDLE,
    STATE_RESTING,
    TEMP_CELSIUS,
)

_LOGGER = logging.getLogger(__name__)

# Temperature history settings
TEMP_HISTORY_MAX_SAMPLES = 60  # Store up to 60 samples
TEMP_HISTORY_INTERVAL_SECONDS = 30  # Sample every 30 seconds
MIN_RATE_CALC_TIME_MINUTES = 0.5  # Minimum time for reliable rate calculation
ETA_CHANGE_THRESHOLD_MINUTES = 2  # Fire event if ETA changes by this much

# Light color gradient from cold (blue) to hot (red)
# Uses RGB values for color temperature progression
LIGHT_COLOR_COLD = (66, 135, 245)    # Cold blue at room temp (23°C)
LIGHT_COLOR_WARM = (255, 165, 0)     # Warm orange (midpoint)
LIGHT_COLOR_HOT = (255, 0, 0)        # Deep red at target temp
LIGHT_COLOR_WHITE = (255, 255, 255)  # White for rest complete
LIGHT_START_TEMP_C = 23              # Temperature at which light starts (room temp)


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Kitchen Cooking Engine sensors."""
    temp_sensor = config_entry.data.get(CONF_TEMPERATURE_SENSOR)
    ambient_sensor = config_entry.data.get(CONF_AMBIENT_SENSOR)
    battery_sensor = config_entry.data.get(CONF_BATTERY_SENSOR)
    indicator_light = config_entry.data.get(CONF_INDICATOR_LIGHT)
    notify_service = config_entry.data.get(CONF_NOTIFY_SERVICE)
    tts_entity = config_entry.data.get(CONF_TTS_ENTITY)
    media_player = config_entry.data.get(CONF_MEDIA_PLAYER)
    temp_unit = config_entry.data.get(CONF_TEMPERATURE_UNIT, TEMP_CELSIUS)
    persistent_notifications = config_entry.data.get(CONF_PERSISTENT_NOTIFICATIONS, True)
    
    # Appliance device control entities
    power_outlet = config_entry.data.get(CONF_POWER_OUTLET)
    start_button = config_entry.data.get(CONF_START_BUTTON)
    auto_shutoff = config_entry.data.get(CONF_AUTO_SHUTOFF, True)
    auto_start = config_entry.data.get(CONF_AUTO_START, False)
    
    # Get appliance type (critical for frontend filtering)
    appliance_type = config_entry.data.get("appliance_type", "meater_probe")

    cooking_session = CookingSessionSensor(
        hass,
        config_entry.entry_id,
        temp_sensor,
        ambient_sensor,
        battery_sensor,
        indicator_light,
        notify_service,
        tts_entity,
        media_player,
        temp_unit,
        power_outlet,
        start_button,
        auto_shutoff,
        auto_start,
        appliance_type,
        persistent_notifications,
    )
    
    entities = [cooking_session]

    # Store reference to the entity for service handlers
    # Ensure the data structure exists
    if DOMAIN not in hass.data:
        hass.data[DOMAIN] = {}
    if config_entry.entry_id not in hass.data[DOMAIN]:
        hass.data[DOMAIN][config_entry.entry_id] = {}
    if not isinstance(hass.data[DOMAIN][config_entry.entry_id], dict):
        hass.data[DOMAIN][config_entry.entry_id] = {}
    
    hass.data[DOMAIN][config_entry.entry_id]["entities"] = entities

    async_add_entities(entities)


class _CookingSessionRestoreData(ExtraStoredData):
    """Session snapshot persisted so an in-progress cook survives a restart."""

    def __init__(self, data: dict[str, Any]) -> None:
        self._data = data

    def as_dict(self) -> dict[str, Any]:
        """Return the snapshot as a JSON-serializable dict."""
        return self._data


class CookingSessionSensor(SensorEntity, RestoreEntity):
    """Sensor representing a cooking session."""

    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_icon = "mdi:food-steak"

    def __init__(
        self,
        hass: HomeAssistant,
        entry_id: str,
        temp_sensor: str,
        ambient_sensor: str | None,
        battery_sensor: str | None,
        indicator_light: str | None,
        notify_service: str | None,
        tts_entity: str | None,
        media_player: str | None,
        temp_unit: str,
        power_outlet: str | None = None,
        start_button: str | None = None,
        auto_shutoff: bool = True,
        auto_start: bool = False,
        appliance_type: str = "meater_probe",
        persistent_notifications: bool = True,
    ) -> None:
        """Initialize the cooking session sensor."""
        self._hass = hass
        self._entry_id = entry_id
        self._temp_sensor = temp_sensor
        self._ambient_sensor = ambient_sensor
        self._battery_sensor = battery_sensor
        self._indicator_light = indicator_light
        self._notify_service = notify_service.strip() if notify_service else None
        self._tts_entity = tts_entity.strip() if tts_entity else None
        self._media_player = media_player.strip() if media_player else None
        self._temp_unit = temp_unit
        self._persistent_notifications = persistent_notifications
        
        # Appliance device control
        self._power_outlet = power_outlet.strip() if power_outlet else None
        self._start_button = start_button.strip() if start_button else None
        self._auto_shutoff_enabled = auto_shutoff
        self._auto_start_enabled = auto_start
        
        # Store appliance type for frontend filtering
        self._appliance_type = appliance_type

        # Session state
        self._state = STATE_IDLE
        self._protein: str | None = None
        self._cut: str | None = None
        self._cut_display: str | None = None
        self._cut_id: int | str | None = None
        self._doneness: str | None = None
        self._cooking_method: str | None = None
        self._target_temp_c: int | None = None
        self._target_temp_f: int | None = None
        self._min_temp_c: int | None = None
        self._min_temp_f: int | None = None
        self._max_temp_c: int | None = None
        self._max_temp_f: int | None = None
        self._current_temp: float | None = None
        self._ambient_temp: float | None = None
        self._battery_level: float | None = None
        self._session_start: datetime | None = None
        self._rest_start: datetime | None = None
        self._progress: float = 0.0
        self._rest_time_min: int = 0
        self._rest_time_max: int = 0
        self._usda_safe: bool = False
        self._carryover_temp_c: int = 0
        
        # Temperature history for ETA calculation and graphing
        # Each entry: {"time": datetime, "tip_temp": float, "ambient_temp": float|None}
        self._temp_history: deque = deque(maxlen=TEMP_HISTORY_MAX_SAMPLES)
        self._full_cook_history: list = []  # Complete history for the current cook
        self._last_eta: int | None = None
        self._five_min_alert_fired: bool = False
        self._cook_notes: str = ""  # Notes for current cook
        self._custom_target_temp_c: int | None = None  # User fine-tuned target
        self._data_source: str | None = None  # "international" or "swedish"
        self._peak_temp_c: float | None = None  # Peak temp during cook
        self._final_temp_after_rest: float | None = None  # Temp when rest completed
        
        # Timer for rest countdown
        self._rest_timer_unsub = None
        
        # Indicator light state (saved when cook starts)
        self._light_original_state: dict | None = None
        self._light_flash_task: asyncio.Task | None = None
        
        # Phase 4: Multi-appliance session tracking
        self._active_appliances: list[str] = []  # List of appliance IDs involved in session
        self._primary_appliance: str | None = None  # Main appliance (e.g., oven)
        self._secondary_appliances: list[str] = []  # Support appliances (e.g., probe)
        self._multi_cook_session_id: str | None = None  # Reference to coordinator session

        # Entity attributes
        self._attr_unique_id = f"{DOMAIN}_{entry_id}_session"
        self._attr_name = "Cooking Session"
        
        # Device info - group entities under a device
        # Extract sensor name for device identification
        sensor_name = temp_sensor.split(".")[-1] if temp_sensor else "unknown"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name=f"Kitchen Cooking Engine ({sensor_name})",
            manufacturer="Kitchen Cooking Engine",
            model="Cooking Session",
            sw_version="0.1.2.9",
        )

    def _sensor_temp_c(self, state) -> float:
        """Normalize a source sensor reading to Celsius using its own unit."""
        value = float(state.state)
        unit = state.attributes.get("unit_of_measurement")
        if unit in ("°F", "F", "degF"):
            return (value - 32) * 5 / 9
        if unit in ("°C", "C", "degC"):
            return value
        # Only fall back to the KCE setting when the source has no unit metadata.
        if not unit:
            return (value - 32) * 5 / 9 if self._temp_unit != TEMP_CELSIUS else value
        raise ValueError(f"Unsupported temperature unit {unit!r}")

    def _to_celsius(self, temp: float) -> float:
        """Session readings are already normalized to Celsius on ingestion."""
        return temp

    @property
    def native_value(self) -> str:
        """Return the state of the sensor."""
        return self._state

    @property
    def icon(self) -> str:
        """Return the icon based on cooking state."""
        state_icons = {
            STATE_IDLE: "mdi:food-steak",
            STATE_COOKING: "mdi:fire",
            STATE_APPROACHING: "mdi:thermometer-alert",
            STATE_GOAL_REACHED: "mdi:check-circle",
            STATE_RESTING: "mdi:timer-sand",
            STATE_COMPLETE: "mdi:silverware-fork-knife",
        }
        return state_icons.get(self._state, "mdi:food-steak")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return entity specific state attributes."""
        attrs = {
            ATTR_PROTEIN: self._protein,
            ATTR_CUT: self._cut,
            ATTR_CUT_DISPLAY: self._cut_display,
            ATTR_DONENESS: self._doneness,
            ATTR_COOKING_METHOD: self._cooking_method,
            ATTR_TARGET_TEMP_C: self._target_temp_c,
            ATTR_TARGET_TEMP_F: self._target_temp_f,
            ATTR_MIN_TEMP_C: self._min_temp_c,
            ATTR_MIN_TEMP_F: self._min_temp_f,
            ATTR_MAX_TEMP_C: self._max_temp_c,
            ATTR_MAX_TEMP_F: self._max_temp_f,
            ATTR_CURRENT_TEMP: self._current_temp,
            ATTR_AMBIENT_TEMP: self._ambient_temp,
            ATTR_BATTERY_LEVEL: self._battery_level,
            ATTR_PROGRESS: round(self._progress, 1),
            ATTR_USDA_SAFE: self._usda_safe,
            ATTR_REST_TIME_MINUTES: f"{self._rest_time_min}-{self._rest_time_max}",
            ATTR_NOTES: self._cook_notes,
            # Expose sensor entity IDs for HA history graph
            "tip_sensor": self._temp_sensor,
            "ambient_sensor": self._ambient_sensor,
            # Appliance type for frontend filtering (CRITICAL!)
            "appliance_type": self._appliance_type,
            # Phase 4: Multi-appliance session attributes
            ATTR_ACTIVE_APPLIANCES: self._active_appliances,
            ATTR_PRIMARY_APPLIANCE: self._primary_appliance,
            ATTR_SECONDARY_APPLIANCES: self._secondary_appliances,
            ATTR_MULTI_COOK_SESSION_ID: self._multi_cook_session_id,
        }

        if self._session_start:
            attrs[ATTR_SESSION_START] = self._session_start.isoformat()

        if self._rest_start:
            attrs[ATTR_REST_START] = self._rest_start.isoformat()
            # Calculate remaining rest time
            rest_elapsed = (dt_util.utcnow() - self._rest_start).total_seconds() / 60
            rest_remaining = max(0, self._rest_time_min - rest_elapsed)
            attrs[ATTR_REST_TIME_REMAINING] = round(rest_remaining, 1)

        # Calculate ETA if cooking
        if self._state in (STATE_COOKING, STATE_APPROACHING) and self._current_temp and self._target_temp_c:
            eta = self._calculate_eta()
            if eta is not None:
                attrs[ATTR_ETA_MINUTES] = eta

        # Include temperature history for graphing (last 60 entries to limit attribute size)
        if self._state not in (STATE_IDLE,) and self._full_cook_history:
            attrs[ATTR_TEMP_HISTORY] = self._full_cook_history[-60:]

        return attrs

    @property
    def extra_restore_state_data(self) -> _CookingSessionRestoreData | None:
        """Return the session state that must survive a Home Assistant restart."""
        if self._state == STATE_IDLE:
            return None

        return _CookingSessionRestoreData(
            {
                "state": self._state,
                "protein": self._protein,
                "cut": self._cut,
                "cut_display": self._cut_display,
                "cut_id": self._cut_id,
                "doneness": self._doneness,
                "cooking_method": self._cooking_method,
                "target_temp_c": self._target_temp_c,
                "target_temp_f": self._target_temp_f,
                "min_temp_c": self._min_temp_c,
                "min_temp_f": self._min_temp_f,
                "max_temp_c": self._max_temp_c,
                "max_temp_f": self._max_temp_f,
                "rest_time_min": self._rest_time_min,
                "rest_time_max": self._rest_time_max,
                "usda_safe": self._usda_safe,
                "carryover_temp_c": self._carryover_temp_c,
                "custom_target_temp_c": self._custom_target_temp_c,
                "data_source": self._data_source,
                "notes": self._cook_notes,
                "session_start": (
                    self._session_start.isoformat() if self._session_start else None
                ),
                "rest_start": (
                    self._rest_start.isoformat() if self._rest_start else None
                ),
                "progress": self._progress,
                "peak_temp_c": self._peak_temp_c,
                "final_temp_after_rest": self._final_temp_after_rest,
                "five_min_alert_fired": self._five_min_alert_fired,
                "light_original_state": self._light_original_state,
                "temp_history": self._full_cook_history[-TEMP_HISTORY_MAX_SAMPLES:],
                "history_unit": "C",
                "multi_cook_session_id": self._multi_cook_session_id,
                "active_appliances": self._active_appliances,
                "primary_appliance": self._primary_appliance,
                "secondary_appliances": self._secondary_appliances,
            }
        )

    async def async_added_to_hass(self) -> None:
        """Register callbacks when entity is added."""
        await super().async_added_to_hass()

        # Restore an in-progress cook after a Home Assistant restart
        restored = await self._async_restore_session_state()

        # Track temperature sensor changes
        if self._temp_sensor:
            self.async_on_remove(
                async_track_state_change_event(
                    self._hass,
                    [self._temp_sensor],
                    self._async_temp_changed,
                )
            )

        # Track ambient sensor changes
        if self._ambient_sensor:
            self.async_on_remove(
                async_track_state_change_event(
                    self._hass,
                    [self._ambient_sensor],
                    self._async_ambient_changed,
                )
            )

        # Track battery sensor changes
        if self._battery_sensor:
            self.async_on_remove(
                async_track_state_change_event(
                    self._hass,
                    [self._battery_sensor],
                    self._async_battery_changed,
                )
            )

        # Get initial values
        await self._async_update_sensors()

        if restored:
            self.async_write_ha_state()

    async def async_will_remove_from_hass(self) -> None:
        """Clean up when entity is removed."""
        if self._rest_timer_unsub:
            self._rest_timer_unsub()
            self._rest_timer_unsub = None

    @callback
    def _async_temp_changed(self, event) -> None:
        """Handle temperature sensor state changes."""
        new_state = event.data.get("new_state")
        if new_state is None or new_state.state in ("unknown", "unavailable"):
            return

        try:
            new_temp = self._sensor_temp_c(new_state)
            self._current_temp = new_temp
            
            # Track peak temperature during cook
            if self._state in (STATE_COOKING, STATE_APPROACHING, STATE_GOAL_REACHED):
                current_c = self._to_celsius(new_temp)
                if self._peak_temp_c is None or current_c > self._peak_temp_c:
                    self._peak_temp_c = current_c
            
            # Record temperature history for ETA calculation and graphing
            if self._state in (STATE_COOKING, STATE_APPROACHING, STATE_GOAL_REACHED, STATE_RESTING):
                now = datetime.now()
                history_entry = {
                    "time": now.isoformat(),
                    "tip_temp": new_temp,
                    "ambient_temp": self._ambient_temp,
                }
                # For ETA calculation (uses temp key for backwards compatibility)
                self._temp_history.append({
                    "time": now,
                    "temp": new_temp,
                })
                # Full history for graphing
                self._full_cook_history.append(history_entry)
            
            self._update_cooking_state()
            self.async_write_ha_state()
        except ValueError:
            _LOGGER.warning("Invalid temperature value: %s", new_state.state)

    @callback
    def _async_ambient_changed(self, event) -> None:
        """Handle ambient sensor state changes."""
        new_state = event.data.get("new_state")
        if new_state is None or new_state.state in ("unknown", "unavailable"):
            return

        try:
            self._ambient_temp = self._sensor_temp_c(new_state)
            self.async_write_ha_state()
        except ValueError:
            _LOGGER.warning("Invalid ambient temperature: %s", new_state.state)

    @callback
    def _async_battery_changed(self, event) -> None:
        """Handle battery sensor state changes."""
        new_state = event.data.get("new_state")
        if new_state is None or new_state.state in ("unknown", "unavailable"):
            return

        try:
            self._battery_level = float(new_state.state)
            self.async_write_ha_state()
        except ValueError:
            _LOGGER.warning("Invalid battery level: %s", new_state.state)

    async def _async_update_sensors(self) -> None:
        """Update values from all configured sensors."""
        if self._temp_sensor:
            state = self._hass.states.get(self._temp_sensor)
            if state and state.state not in ("unknown", "unavailable"):
                try:
                    self._current_temp = self._sensor_temp_c(state)
                except ValueError:
                    pass

        if self._ambient_sensor:
            state = self._hass.states.get(self._ambient_sensor)
            if state and state.state not in ("unknown", "unavailable"):
                try:
                    self._ambient_temp = self._sensor_temp_c(state)
                except ValueError:
                    pass

        if self._battery_sensor:
            state = self._hass.states.get(self._battery_sensor)
            if state and state.state not in ("unknown", "unavailable"):
                try:
                    self._battery_level = float(state.state)
                except ValueError:
                    pass

    async def _async_restore_session_state(self) -> bool:
        """Restore the cooking session saved before the last restart."""
        last_data = await self.async_get_last_extra_data()
        if last_data is None:
            return False

        data = last_data.as_dict()
        state = data.get("state")
        if state not in (
            STATE_COOKING,
            STATE_APPROACHING,
            STATE_GOAL_REACHED,
            STATE_RESTING,
            STATE_COMPLETE,
        ):
            return False
        if data.get("target_temp_c") is None:
            # A session without a target temperature cannot be resumed.
            return False

        def _as_datetime(value: Any, *, aware: bool) -> datetime | None:
            """Parse a stored ISO timestamp, matching the in-memory convention."""
            if not isinstance(value, str):
                return None
            parsed = dt_util.parse_datetime(value)
            if parsed is None:
                return None
            if aware:
                return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt_util.UTC)
            return parsed.replace(tzinfo=None)

        self._state = state
        self._protein = data.get("protein")
        self._cut = data.get("cut")
        self._cut_display = data.get("cut_display") or data.get("cut")
        self._cut_id = data.get("cut_id")
        self._doneness = data.get("doneness")
        self._cooking_method = data.get("cooking_method")
        self._target_temp_c = data.get("target_temp_c")
        self._target_temp_f = data.get("target_temp_f")
        self._min_temp_c = data.get("min_temp_c")
        self._min_temp_f = data.get("min_temp_f")
        self._max_temp_c = data.get("max_temp_c")
        self._max_temp_f = data.get("max_temp_f")
        self._rest_time_min = data.get("rest_time_min") or 0
        self._rest_time_max = data.get("rest_time_max") or 0
        self._usda_safe = bool(data.get("usda_safe", False))
        self._carryover_temp_c = data.get("carryover_temp_c") or 0
        self._custom_target_temp_c = data.get("custom_target_temp_c")
        self._data_source = data.get("data_source")
        self._cook_notes = data.get("notes") or ""
        self._progress = data.get("progress") or 0.0
        self._peak_temp_c = data.get("peak_temp_c")
        self._final_temp_after_rest = data.get("final_temp_after_rest")
        self._five_min_alert_fired = bool(data.get("five_min_alert_fired", False))
        self._light_original_state = data.get("light_original_state")
        self._multi_cook_session_id = data.get("multi_cook_session_id")
        self._active_appliances = data.get("active_appliances") or []
        self._primary_appliance = data.get("primary_appliance")
        self._secondary_appliances = data.get("secondary_appliances") or []
        self._session_start = _as_datetime(data.get("session_start"), aware=False)
        self._rest_start = _as_datetime(data.get("rest_start"), aware=True)

        # Rebuild the temperature history used for ETA and the temperature graph
        self._temp_history.clear()
        self._full_cook_history.clear()
        # Legacy snapshots stored raw sensor units, so their history cannot be trusted.
        for entry in (data.get("temp_history") or []) if data.get("history_unit") == "C" else []:
            if not isinstance(entry, dict):
                continue
            entry_time = _as_datetime(entry.get("time"), aware=False)
            try:
                tip_temp = float(entry.get("tip_temp"))
            except (TypeError, ValueError):
                continue
            if entry_time is None:
                continue
            self._full_cook_history.append(
                {
                    "time": entry.get("time"),
                    "tip_temp": tip_temp,
                    "ambient_temp": entry.get("ambient_temp"),
                }
            )
            self._temp_history.append({"time": entry_time, "temp": tip_temp})

        if self._state == STATE_RESTING:
            self._start_rest_timer()

        _LOGGER.info(
            "Restored cooking session: %s (%s) - state %s",
            self._cut_display,
            self._doneness,
            self._state,
        )
        return True

    def _start_rest_timer(self) -> None:
        """Arm the periodic rest countdown timer."""
        if self._rest_timer_unsub:
            self._rest_timer_unsub()
        self._rest_timer_unsub = async_track_time_interval(
            self._hass,
            self._async_rest_timer_tick,
            timedelta(seconds=30),  # Check every 30 seconds
        )

    def _update_cooking_state(self) -> None:
        """Update cooking state based on current temperature."""
        if self._state == STATE_IDLE or not self._target_temp_c:
            return

        if self._current_temp is None:
            return

        # Convert to Celsius for comparison
        current_c = self._to_celsius(self._current_temp)

        # Calculate progress (0-100%)
        if self._min_temp_c and self._target_temp_c:
            start_temp = min(current_c, self._min_temp_c - PROGRESS_START_OFFSET_C)
            temp_range = self._target_temp_c - start_temp
            if temp_range > 0:
                self._progress = min(
                    100.0, max(0.0, (current_c - start_temp) / temp_range * 100)
                )
        
        # Update indicator light color based on temperature
        if self._indicator_light and self._state in (STATE_COOKING, STATE_APPROACHING):
            self._hass.async_create_task(self._update_indicator_light())

        # Check for 5-minute remaining alert and ETA changes
        if self._state == STATE_COOKING:
            eta = self._calculate_eta()
            if eta is not None:
                # Check for significant ETA change (fire event directly to avoid recursion)
                if self._last_eta is not None and abs(eta - self._last_eta) > ETA_CHANGE_THRESHOLD_MINUTES:
                    self._hass.bus.async_fire(EVENT_ETA_CHANGED, {
                        "entity_id": self.entity_id,
                        "previous_eta": self._last_eta,
                        "new_eta": eta,
                    })
                    _LOGGER.debug("ETA changed from %d to %d minutes", self._last_eta, eta)
                self._last_eta = eta
                
                # Check for 5-minute remaining alert
                if not self._five_min_alert_fired and eta <= FIVE_MIN_REMAINING_THRESHOLD and eta > 0:
                    self._five_min_alert_fired = True
                    self._fire_event(EVENT_FIVE_MINUTES_REMAINING)
                    _LOGGER.info(
                        "5 minutes remaining for %s - ETA: %d minutes",
                        self._cut_display,
                        eta,
                    )

        # State transitions with event firing
        if self._state == STATE_COOKING:
            # Check if approaching target
            if current_c >= self._target_temp_c - APPROACHING_THRESHOLD_C:
                self._state = STATE_APPROACHING
                self._fire_event(EVENT_APPROACHING_TARGET)
                _LOGGER.info(
                    "Approaching target: %s at %.1f°C (target: %d°C)",
                    self._cut_display,
                    current_c,
                    self._target_temp_c,
                )
        elif self._state == STATE_APPROACHING:
            # Check if goal reached
            if current_c >= self._target_temp_c:
                self._state = STATE_GOAL_REACHED
                self._fire_event(EVENT_GOAL_REACHED)
                # Start flashing the light to indicate user action needed
                if self._indicator_light:
                    self._hass.async_create_task(self._start_light_flash())
                _LOGGER.info(
                    "Goal reached: %s at %.1f°C - Time to rest!",
                    self._cut_display,
                    current_c,
                )
        elif self._state == STATE_RESTING:
            # Resting state is managed by service calls and timer
            pass

    def _fire_event(self, event_type: str, extra_data: dict | None = None) -> None:
        """Fire an event with current cooking session data and send notifications."""
        event_data = {
            "entity_id": self.entity_id,
            "protein": self._protein,
            "cut": self._cut,
            "cut_display": self._cut_display,
            "doneness": self._doneness,
            "cooking_method": self._cooking_method,
            "target_temp_c": self._target_temp_c,
            "target_temp_f": self._target_temp_f,
            "current_temp": self._current_temp,
            "ambient_temp": self._ambient_temp,
            "battery_level": self._battery_level,
            "progress": round(self._progress, 1),
            "rest_time_min": self._rest_time_min,
            "rest_time_max": self._rest_time_max,
        }
        
        # Add ETA if available
        eta = self._calculate_eta()
        if eta is not None:
            event_data["eta_minutes"] = eta
            
        # Merge any extra data
        if extra_data:
            event_data.update(extra_data)
            
        self._hass.bus.async_fire(event_type, event_data)
        _LOGGER.debug("Fired event %s with data: %s", event_type, event_data)
        
        # Send Home Assistant notifications for important events
        self._send_notification(event_type, event_data)

    def _send_notification(self, event_type: str, event_data: dict) -> None:
        """Send notifications for cooking events via persistent_notification, mobile app, and TTS."""
        cut_display = event_data.get('cut_display', 'Your food')
        target_temp = event_data.get('target_temp_c', '')
        
        notification_map = {
            EVENT_APPROACHING_TARGET: {
                "title": "🔥 Almost There!",
                "message": f"{cut_display} is approaching target temperature ({target_temp}°C)",
                "tts_message": f"Attention! Your {cut_display} is approaching the target temperature of {target_temp} degrees.",
                "notification_id": f"cooking_approaching_{self.entity_id}",
            },
            EVENT_FIVE_MINUTES_REMAINING: {
                "title": "⏰ 5 Minutes Remaining!",
                "message": f"{cut_display} will reach target in about 5 minutes",
                "tts_message": f"5 minutes remaining! Your {cut_display} will be done in about 5 minutes.",
                "notification_id": f"cooking_5min_{self.entity_id}",
            },
            EVENT_GOAL_REACHED: {
                "title": "✅ Target Reached!",
                "message": f"{cut_display} has reached {target_temp}°C - Time to rest!",
                "tts_message": f"Target reached! Your {cut_display} has reached {target_temp} degrees. Time to let it rest.",
                "notification_id": f"cooking_goal_{self.entity_id}",
            },
            EVENT_REST_COMPLETE: {
                "title": "🍽️ Ready to Serve!",
                "message": f"{cut_display} has finished resting and is ready to serve!",
                "tts_message": f"Ready to serve! Your {cut_display} has finished resting and is ready to eat.",
                "notification_id": f"cooking_complete_{self.entity_id}",
            },
        }
        
        notification = notification_map.get(event_type)
        if notification:
            # Create persistent notification in Home Assistant UI (if enabled)
            if self._persistent_notifications:
                self._hass.async_create_task(
                    self._hass.services.async_call(
                        "persistent_notification",
                        "create",
                        {
                            "title": notification["title"],
                            "message": notification["message"],
                            "notification_id": notification["notification_id"],
                        },
                    )
                )
            
            # Send push notification to mobile app if configured
            if self._notify_service:
                self._hass.async_create_task(
                    self._hass.services.async_call(
                        "notify",
                        self._notify_service,
                        {
                            "title": notification["title"],
                            "message": notification["message"],
                            "data": {
                                "tag": notification["notification_id"],
                                "importance": "high",
                                "channel": "cooking_alerts",
                            },
                        },
                    )
                )
                _LOGGER.debug("Sent mobile notification: %s", notification["title"])
            
            # Send TTS announcement if configured
            if self._tts_entity and self._media_player:
                self._hass.async_create_task(
                    self._hass.services.async_call(
                        "tts",
                        "speak",
                        {
                            "media_player_entity_id": self._media_player,
                            "message": notification["tts_message"],
                            "cache": True,
                        },
                        target={"entity_id": self._tts_entity},
                    )
                )
                _LOGGER.debug("Sent TTS announcement to %s via %s: %s", 
                             self._media_player, self._tts_entity, notification["tts_message"])
            
            _LOGGER.debug("Sent notification: %s", notification["title"])

    # ---- Indicator Light Control Methods ----
    
    async def _save_light_state(self) -> None:
        """Save the current state of the indicator light before taking control."""
        if not self._indicator_light:
            return
            
        light_state = self._hass.states.get(self._indicator_light)
        if light_state:
            self._light_original_state = {
                "state": light_state.state,
                "brightness": light_state.attributes.get("brightness"),
                "rgb_color": light_state.attributes.get("rgb_color"),
                "hs_color": light_state.attributes.get("hs_color"),
                "color_temp": light_state.attributes.get("color_temp"),
            }
            _LOGGER.debug("Saved light state: %s", self._light_original_state)
    
    async def _restore_light_state(self) -> None:
        """Restore the indicator light to its original state."""
        if not self._indicator_light or not self._light_original_state:
            return
        
        # Stop any flashing
        await self._stop_light_flash()
        
        try:
            if self._light_original_state["state"] == "off":
                await self._hass.services.async_call(
                    "light", "turn_off",
                    {"entity_id": self._indicator_light}
                )
            else:
                service_data = {"entity_id": self._indicator_light}
                if self._light_original_state.get("brightness"):
                    service_data["brightness"] = self._light_original_state["brightness"]
                if self._light_original_state.get("rgb_color"):
                    service_data["rgb_color"] = self._light_original_state["rgb_color"]
                elif self._light_original_state.get("hs_color"):
                    service_data["hs_color"] = self._light_original_state["hs_color"]
                elif self._light_original_state.get("color_temp"):
                    service_data["color_temp"] = self._light_original_state["color_temp"]
                    
                await self._hass.services.async_call("light", "turn_on", service_data)
                
            _LOGGER.debug("Restored light to original state")
        except Exception as e:
            _LOGGER.warning("Failed to restore light state: %s", e)
        
        self._light_original_state = None
    
    def _calculate_temp_color(self, current_temp_c: float, target_temp_c: float) -> tuple[int, int, int]:
        """Calculate RGB color based on temperature.
        
        Transitions from cold blue (23°C) -> warm orange (midpoint) -> deep red (target).
        """
        if current_temp_c is None or target_temp_c is None:
            return LIGHT_COLOR_COLD
        
        # Calculate progress from 23°C to target
        temp_range = target_temp_c - LIGHT_START_TEMP_C
        if temp_range <= 0:
            return LIGHT_COLOR_HOT
        
        current_progress = (current_temp_c - LIGHT_START_TEMP_C) / temp_range
        current_progress = max(0, min(1, current_progress))  # Clamp 0-1
        
        if current_progress <= 0.5:
            # Transition from blue to orange (0-50%)
            t = current_progress / 0.5
            r = int(LIGHT_COLOR_COLD[0] + (LIGHT_COLOR_WARM[0] - LIGHT_COLOR_COLD[0]) * t)
            g = int(LIGHT_COLOR_COLD[1] + (LIGHT_COLOR_WARM[1] - LIGHT_COLOR_COLD[1]) * t)
            b = int(LIGHT_COLOR_COLD[2] + (LIGHT_COLOR_WARM[2] - LIGHT_COLOR_COLD[2]) * t)
        else:
            # Transition from orange to deep red (50-100%)
            t = (current_progress - 0.5) / 0.5
            r = int(LIGHT_COLOR_WARM[0] + (LIGHT_COLOR_HOT[0] - LIGHT_COLOR_WARM[0]) * t)
            g = int(LIGHT_COLOR_WARM[1] + (LIGHT_COLOR_HOT[1] - LIGHT_COLOR_WARM[1]) * t)
            b = int(LIGHT_COLOR_WARM[2] + (LIGHT_COLOR_HOT[2] - LIGHT_COLOR_WARM[2]) * t)
        
        return (r, g, b)
    
    async def _update_indicator_light(self) -> None:
        """Update the indicator light color based on current temperature."""
        if not self._indicator_light:
            return
        
        # Only update during active cooking states
        if self._state not in (STATE_COOKING, STATE_APPROACHING):
            return
        
        if not self._current_temp or not self._target_temp_c:
            return
        
        current_c = self._to_celsius(self._current_temp)
        rgb_color = self._calculate_temp_color(current_c, self._target_temp_c)
        
        try:
            await self._hass.services.async_call(
                "light", "turn_on",
                {
                    "entity_id": self._indicator_light,
                    "rgb_color": list(rgb_color),
                    "brightness": 255,
                }
            )
        except Exception as e:
            _LOGGER.warning("Failed to update indicator light: %s", e)
    
    async def _update_rest_light_color(self, rest_elapsed: float, rest_total: float) -> None:
        """Update indicator light during rest phase (red → white transition)."""
        if not self._indicator_light or rest_total <= 0:
            return
        
        # Calculate progress through rest period (0 = start, 1 = complete)
        progress = min(1.0, rest_elapsed / rest_total)
        
        # Interpolate from hot red to white
        r = int(LIGHT_COLOR_HOT[0] + (LIGHT_COLOR_WHITE[0] - LIGHT_COLOR_HOT[0]) * progress)
        g = int(LIGHT_COLOR_HOT[1] + (LIGHT_COLOR_WHITE[1] - LIGHT_COLOR_HOT[1]) * progress)
        b = int(LIGHT_COLOR_HOT[2] + (LIGHT_COLOR_WHITE[2] - LIGHT_COLOR_HOT[2]) * progress)
        
        try:
            await self._hass.services.async_call(
                "light", "turn_on",
                {
                    "entity_id": self._indicator_light,
                    "rgb_color": [r, g, b],
                    "brightness": 255,
                }
            )
        except Exception as e:
            _LOGGER.warning("Failed to update rest light color: %s", e)
    
    async def _start_light_flash(self) -> None:
        """Start flashing the indicator light (for goal reached, rest complete)."""
        if not self._indicator_light:
            return
        
        # Cancel existing flash task
        await self._stop_light_flash()
        
        async def flash_loop():
            """Flash the light on and off."""
            flash_on = True
            try:
                while True:
                    if flash_on:
                        await self._hass.services.async_call(
                            "light", "turn_on",
                            {
                                "entity_id": self._indicator_light,
                                "rgb_color": [0, 255, 0],  # Green for success
                                "brightness": 255,
                            }
                        )
                    else:
                        await self._hass.services.async_call(
                            "light", "turn_on",
                            {
                                "entity_id": self._indicator_light,
                                "brightness": 50,
                            }
                        )
                    flash_on = not flash_on
                    await asyncio.sleep(0.5)
            except asyncio.CancelledError:
                pass
            except Exception as e:
                _LOGGER.warning("Flash loop error: %s", e)
        
        self._light_flash_task = self._hass.async_create_task(flash_loop())
        _LOGGER.debug("Started light flashing")
    
    async def _stop_light_flash(self) -> None:
        """Stop the flashing indicator light."""
        if self._light_flash_task:
            self._light_flash_task.cancel()
            try:
                await self._light_flash_task
            except asyncio.CancelledError:
                pass
            self._light_flash_task = None
            _LOGGER.debug("Stopped light flashing")

    def _calculate_eta(self) -> int | None:
        """Estimate time to reach target temperature.

        Uses temperature history to calculate rise rate for better estimates.
        Falls back to simple calculation if insufficient history.
        """
        if not self._current_temp or not self._target_temp_c:
            return None

        current_c = self._to_celsius(self._current_temp)

        temp_diff = self._target_temp_c - current_c
        if temp_diff <= 0:
            return 0

        # Try to calculate from temperature history
        if len(self._temp_history) >= 3:
            # Get readings from the last 5 minutes for rate calculation
            now = datetime.now()
            recent_samples = [
                s for s in self._temp_history
                if (now - s["time"]).total_seconds() <= 300  # Last 5 minutes
            ]
            
            if len(recent_samples) >= 2:
                # Calculate temperature rise rate (°C per minute)
                first = recent_samples[0]
                last = recent_samples[-1]
                
                first_temp_c = self._to_celsius(first["temp"])
                last_temp_c = self._to_celsius(last["temp"])
                
                temp_change = last_temp_c - first_temp_c
                time_diff_minutes = (last["time"] - first["time"]).total_seconds() / 60
                
                if time_diff_minutes > MIN_RATE_CALC_TIME_MINUTES and temp_change > 0:
                    rise_rate = temp_change / time_diff_minutes  # °C per minute
                    eta = int(temp_diff / rise_rate)
                    return max(0, eta)

        # Fall back to simple estimate based on typical cooking rates
        eta = int(temp_diff * MINUTES_PER_DEGREE_C)
        return eta

    @callback
    def _async_rest_timer_tick(self, now: datetime) -> None:
        """Handle rest timer tick - check if rest is complete."""
        if self._state != STATE_RESTING or self._rest_start is None:
            return
            
        rest_elapsed = (now - self._rest_start).total_seconds() / 60
        
        # Update indicator light color during rest (red → white transition)
        if self._indicator_light and self._rest_time_min > 0:
            self._hass.async_create_task(
                self._update_rest_light_color(rest_elapsed, self._rest_time_min)
            )
        
        # Check if rest time is complete (using minimum rest time)
        # Only fire event once by checking if we haven't recorded final temp yet
        if rest_elapsed >= self._rest_time_min and self._final_temp_after_rest is None:
            # Record final temperature when rest completes
            if self._current_temp:
                self._final_temp_after_rest = self._to_celsius(self._current_temp)
            
            self._fire_event(EVENT_REST_COMPLETE)
            # Start flashing the light to indicate food is ready
            if self._indicator_light:
                self._hass.async_create_task(self._start_light_flash())
            _LOGGER.info(
                "Rest complete for %s after %.1f minutes",
                self._cut_display,
                rest_elapsed,
            )
            # Don't auto-complete, let user manually complete when ready
            
        self.async_write_ha_state()

    def start_cook(
        self,
        protein: str,
        cut: str,
        doneness: str,
        cooking_method: str,
        target_temp_c: int,
        target_temp_f: int,
        min_temp_c: int,
        min_temp_f: int,
        max_temp_c: int,
        max_temp_f: int,
        rest_time_min: int,
        rest_time_max: int,
        usda_safe: bool,
        carryover_temp_c: int,
        cut_display: str | None = None,
        cut_id: int | str | None = None,
        custom_target_temp_c: int | None = None,
        data_source: str | None = None,
    ) -> None:
        """Start a new cooking session."""
        self._protein = protein
        self._cut = cut
        self._cut_display = cut_display or cut
        self._cut_id = cut_id
        self._doneness = doneness
        self._cooking_method = cooking_method
        self._target_temp_c = target_temp_c
        self._target_temp_f = target_temp_f
        self._min_temp_c = min_temp_c
        self._min_temp_f = min_temp_f
        self._max_temp_c = max_temp_c
        self._max_temp_f = max_temp_f
        self._rest_time_min = rest_time_min
        self._rest_time_max = rest_time_max
        self._usda_safe = usda_safe
        self._carryover_temp_c = carryover_temp_c
        self._custom_target_temp_c = custom_target_temp_c  # Store for preferences
        self._data_source = data_source  # Store for history
        self._session_start = datetime.now()
        self._rest_start = None
        self._state = STATE_COOKING
        self._progress = 0.0
        self._temp_history.clear()
        self._full_cook_history.clear()  # Clear graph history
        self._cook_notes = ""  # Clear notes
        self._last_eta = None
        self._five_min_alert_fired = False
        self._peak_temp_c = None  # Track peak temperature during cook
        self._final_temp_after_rest = None  # Track temp when rest completed
        
        # Save indicator light state and take control
        if self._indicator_light:
            self._hass.async_create_task(self._save_light_state())
            self._hass.async_create_task(self._update_indicator_light())
        
        # Fire cook started event
        self._fire_event(EVENT_COOK_STARTED)
        
        self.async_write_ha_state()
        _LOGGER.info(
            "Started cooking session: %s (%s) - Target: %d°C (%d°F)",
            self._cut_display,
            self._doneness,
            self._target_temp_c,
            self._target_temp_f,
        )

    def stop_cook(self) -> None:
        """Stop the current cooking session."""
        _LOGGER.info("Stopped cooking session")
        
        # Fire event before resetting state
        self._fire_event(EVENT_COOK_STOPPED)
        
        # Restore indicator light to original state
        if self._indicator_light:
            self._hass.async_create_task(self._restore_light_state())
        
        self._state = STATE_IDLE
        self._progress = 0.0
        self._temp_history.clear()
        self._last_eta = None
        self._five_min_alert_fired = False
        
        # Cancel rest timer if running
        if self._rest_timer_unsub:
            self._rest_timer_unsub()
            self._rest_timer_unsub = None
            
        self.async_write_ha_state()

    def start_rest(self) -> None:
        """Start the resting phase."""
        _LOGGER.info(
            "Started rest phase - Rest time: %d-%d minutes",
            self._rest_time_min,
            self._rest_time_max,
        )
        self._state = STATE_RESTING
        self._rest_start = dt_util.utcnow()
        
        # Stop flashing and set initial rest color (red)
        if self._indicator_light:
            self._hass.async_create_task(self._stop_light_flash())
            # Set initial rest color (hot red - will transition to white)
            self._hass.async_create_task(
                self._update_rest_light_color(0, self._rest_time_min)
            )
        
        # Fire rest started event
        self._fire_event(EVENT_REST_START)
        
        # Start timer to track rest time
        self._start_rest_timer()
        
        self.async_write_ha_state()

    def set_notes(self, notes: str) -> None:
        """Set notes for the current cook."""
        self._cook_notes = notes
        self.async_write_ha_state()

    def set_target(self, target_temp_c: int) -> None:
        """Update the target temperature during an active cook."""
        if self._state == STATE_IDLE:
            _LOGGER.warning("set_target called but no cook is active")
            return
        _LOGGER.info(
            "Updating target temperature from %s°C to %d°C",
            self._target_temp_c,
            target_temp_c,
        )
        self._target_temp_c = target_temp_c
        self._target_temp_f = round(target_temp_c * 9 / 5 + 32)
        self._custom_target_temp_c = target_temp_c
        # If the new target is higher and we were already in approaching/goal_reached,
        # step the state back so the cook continues normally.
        if self._state in (STATE_APPROACHING, STATE_GOAL_REACHED):
            if self._current_temp is not None:
                current_c = self._to_celsius(self._current_temp)
                if current_c < target_temp_c - APPROACHING_THRESHOLD_C:
                    self._state = STATE_COOKING
                    _LOGGER.info("State rolled back to cooking after target increase")
        # Reset the 5-min alert so it fires again relative to the new target.
        self._five_min_alert_fired = False
        self.async_write_ha_state()

    async def appliance_power_off(self) -> None:
        """Turn off the appliance power outlet."""
        if not self._power_outlet:
            _LOGGER.warning("No power outlet configured for appliance control")
            return
        
        _LOGGER.info(f"Turning off appliance power outlet: {self._power_outlet}")
        
        try:
            await self._hass.services.async_call(
                "switch",
                "turn_off",
                {"entity_id": self._power_outlet},
                blocking=True,
            )
            _LOGGER.info(f"Successfully turned off {self._power_outlet}")
        except Exception as e:
            _LOGGER.error(f"Failed to turn off power outlet {self._power_outlet}: {e}")
    
    async def appliance_start(self) -> None:
        """Trigger the appliance start button."""
        if not self._start_button:
            _LOGGER.warning("No start button configured for appliance control")
            return
        
        _LOGGER.info(f"Triggering appliance start button: {self._start_button}")
        
        try:
            # Press the button (works for button entities and switches)
            if self._start_button.startswith("button."):
                await self._hass.services.async_call(
                    "button",
                    "press",
                    {"entity_id": self._start_button},
                    blocking=True,
                )
            else:
                # For switches or other entities, turn on
                await self._hass.services.async_call(
                    "switch",
                    "turn_on",
                    {"entity_id": self._start_button},
                    blocking=True,
                )
            _LOGGER.info(f"Successfully triggered {self._start_button}")
        except Exception as e:
            _LOGGER.error(f"Failed to trigger start button {self._start_button}: {e}")

    def complete_session(self) -> None:
        """Mark session as complete and save to history."""
        _LOGGER.info("Cooking session completed")
        
        # Auto shut off appliance if enabled
        if self._auto_shutoff_enabled and self._power_outlet:
            _LOGGER.info("Auto-shutoff enabled, turning off appliance")
            self._hass.async_create_task(self.appliance_power_off())
        
        # Save cook to history before clearing state
        self._hass.async_create_task(self._save_cook_to_history())
        
        # Save user preference for this cut
        if self._cut_id:
            self._hass.async_create_task(self._save_cut_preference())
        
        self._state = STATE_COMPLETE
        
        # Restore indicator light to original state
        if self._indicator_light:
            self._hass.async_create_task(self._restore_light_state())
        
        # Cancel rest timer if running
        if self._rest_timer_unsub:
            self._rest_timer_unsub()
            self._rest_timer_unsub = None
            
        self.async_write_ha_state()

    async def _save_cook_to_history(self) -> None:
        """Save completed cook to history."""
        from .storage import async_add_cook_to_history
        
        # Calculate cook duration in minutes
        # Duration is from session start to rest start (active cooking time)
        # If no rest was started, use current time as end
        duration = None
        if self._session_start:
            end_time = self._rest_start if self._rest_start else datetime.now()
            # Handle timezone-aware vs naive datetime mismatch
            # _session_start uses datetime.now() (naive), _rest_start uses dt_util.utcnow() (aware)
            if hasattr(end_time, 'tzinfo') and end_time.tzinfo is not None:
                end_time = end_time.replace(tzinfo=None)
            start_time = self._session_start
            if hasattr(start_time, 'tzinfo') and start_time.tzinfo is not None:
                start_time = start_time.replace(tzinfo=None)
            duration = round((end_time - start_time).total_seconds() / 60, 1)
        
        cook_data = {
            "protein": self._protein,
            "cut": self._cut,
            "cut_display": self._cut_display,
            "cut_id": self._cut_id,
            "doneness": self._doneness,
            "cooking_method": self._cooking_method,
            "target_temp_c": self._target_temp_c,
            "target_temp_f": self._target_temp_f,
            "started_at": self._session_start.isoformat() if self._session_start else None,
            "rest_started_at": self._rest_start.isoformat() if self._rest_start else None,
            "duration": duration,  # Cook duration in minutes (session start to rest start)
            "temp_history": self._full_cook_history,
            "notes": self._cook_notes,
            "final_temp": self._current_temp,
            "peak_temp_c": self._peak_temp_c,  # Highest temp reached during cook
            "final_temp_after_rest": self._final_temp_after_rest,  # Temp when rest completed
            "custom_target_temp_c": self._custom_target_temp_c,  # User fine-tuned temp if any
            "data_source": self._data_source,  # "international" or "swedish" — needed for restart
        }
        
        await async_add_cook_to_history(self._hass, cook_data)
        _LOGGER.info("Saved cook to history: %s", self._cut_display)

    async def _save_cut_preference(self) -> None:
        """Save user preference for this cut including fine-tuned temperature."""
        from .storage import async_set_cut_preference
        
        if self._cut_id:
            await async_set_cut_preference(
                self._hass,
                self._cut_id,
                self._doneness,
                self._custom_target_temp_c,  # Save fine-tuned temperature
                self._cooking_method,
            )
            _LOGGER.debug("Saved cut preference for cut_id: %s", self._cut_id)
