"""Lifecycle cleanup: register once, unregister on last unload.

Regression tests for the leaks R00S approved fixing after PR #128:
API views re-registered on every entry setup, services and the panel
never unregistered on unload, and the panel-data cache timer's
unsubscribe handle discarded so the timer outlived the entry.

Home Assistant is not installed in the test environment, so the HA
modules the component imports are stubbed before importing it under a
throwaway package name.
"""

from __future__ import annotations

import asyncio
import importlib
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock

COMPONENT = (
    Path(__file__).resolve().parents[1]
    / "custom_components"
    / "kitchen_cooking_engine"
)

_TIMER_CALLS: list = []
_TIMER_UNSUBS: list = []


def _stub_module(name: str, **attrs) -> types.ModuleType:
    module = types.ModuleType(name)
    for key, value in attrs.items():
        setattr(module, key, value)
    sys.modules[name] = module
    return module


def _install_stubs() -> None:
    # aiohttp / voluptuous are only used for types and schemas here.
    _stub_module("aiohttp", web=MagicMock())
    vol = _stub_module("voluptuous")
    vol.__getattr__ = lambda name: (lambda *a, **k: object())  # noqa: ARG005

    class _View:
        pass

    class _Platform:
        SENSOR = "sensor"

    def _track_time_interval(hass, action, interval):
        _TIMER_CALLS.append((hass, action, interval))
        unsub = MagicMock(name="timer_unsub")
        _TIMER_UNSUBS.append(unsub)
        return unsub

    _stub_module("homeassistant")
    _stub_module("homeassistant.components")
    _stub_module(
        "homeassistant.components.frontend",
        add_extra_js_url=MagicMock(),
        async_register_built_in_panel=MagicMock(),
        async_remove_panel=MagicMock(),
        remove_extra_js_url=MagicMock(),
    )
    _stub_module(
        "homeassistant.components.http",
        HomeAssistantView=_View,
        StaticPathConfig=MagicMock(),
    )
    _stub_module("homeassistant.config_entries", ConfigEntry=object)
    _stub_module(
        "homeassistant.const", ATTR_ENTITY_ID="entity_id", Platform=_Platform
    )
    _stub_module("homeassistant.core", HomeAssistant=object, ServiceCall=object)
    _stub_module(
        "homeassistant.exceptions",
        ConfigEntryError=type("ConfigEntryError", (Exception,), {}),
        ConfigEntryNotReady=type("ConfigEntryNotReady", (Exception,), {}),
        ServiceValidationError=type("ServiceValidationError", (Exception,), {}),
    )
    _stub_module("homeassistant.helpers")
    cv = _stub_module("homeassistant.helpers.config_validation")
    cv.__getattr__ = lambda name: (lambda *a, **k: object())  # noqa: ARG005
    _stub_module("homeassistant.helpers.entity_registry", async_get=MagicMock())
    _stub_module(
        "homeassistant.helpers.event",
        async_track_time_interval=_track_time_interval,
    )
    _stub_module("homeassistant.util")
    _stub_module("homeassistant.util.dt")


_install_stubs()

# Import the component under a throwaway package so its relative imports
# resolve without a real Home Assistant install.
_spec = importlib.util.spec_from_file_location(
    "kce_lifecycle_test",
    COMPONENT / "__init__.py",
    submodule_search_locations=[str(COMPONENT)],
)
integration = importlib.util.module_from_spec(_spec)
sys.modules["kce_lifecycle_test"] = integration
_spec.loader.exec_module(integration)
api = importlib.import_module("kce_lifecycle_test.api")
panel_data_module = importlib.import_module("kce_lifecycle_test.panel_data")
DOMAIN = integration.DOMAIN


class _FakeServices:
    def __init__(self) -> None:
        self.registered: set[tuple[str, str]] = set()

    def has_service(self, domain: str, service: str) -> bool:
        return (domain, service) in self.registered

    def async_remove(self, domain: str, service: str) -> None:
        self.registered.discard((domain, service))


class _FakeHass:
    def __init__(self) -> None:
        self.data: dict = {}
        self.services = _FakeServices()
        self.http = MagicMock()
        self.config_entries = MagicMock()
        self.config_entries.async_unload_platforms = AsyncMock(return_value=True)


class ApiRegistrationTests(unittest.TestCase):
    def test_double_setup_registers_views_once(self) -> None:
        hass = _FakeHass()
        api.async_register_api(hass)
        first_count = hass.http.register_view.call_count
        self.assertGreater(first_count, 0)
        # Second entry setup / reload must not stack duplicate routes.
        api.async_register_api(hass)
        self.assertEqual(hass.http.register_view.call_count, first_count)


class PanelDataTimerTests(unittest.TestCase):
    def test_timer_handle_kept_and_unsubscribed_on_unload(self) -> None:
        _TIMER_CALLS.clear()
        _TIMER_UNSUBS.clear()
        service = panel_data_module.PanelDataService(_FakeHass(), MagicMock())
        asyncio.run(service.async_setup())
        asyncio.run(service.async_setup())  # double setup: still one timer
        self.assertEqual(len(_TIMER_CALLS), 1)
        asyncio.run(service.async_unload())
        _TIMER_UNSUBS[0].assert_called_once_with()
        asyncio.run(service.async_unload())  # second unload is a no-op
        _TIMER_UNSUBS[0].assert_called_once_with()


class ServiceUnregisterTests(unittest.TestCase):
    def test_unregister_removes_only_our_services(self) -> None:
        hass = _FakeHass()
        for service in integration._REGISTERED_SERVICES:
            hass.services.registered.add((DOMAIN, service))
        hass.services.registered.add(("other_domain", "keep_me"))
        integration._async_unregister_services(hass)
        self.assertEqual(hass.services.registered, {("other_domain", "keep_me")})
        integration._async_unregister_services(hass)  # no error when gone


class UnloadEntryTests(unittest.TestCase):
    def _hass_with_entries(self, entry_ids: list[str]) -> _FakeHass:
        hass = _FakeHass()
        domain_data = {eid: {"config": {}} for eid in entry_ids}
        domain_data.update(
            {
                "panel_registered": True,
                "panel_resource_url": "/kitchen_cooking_engine_panel/x.js?v=1",
                "api_registered": True,
                "static_path_registered": True,
                "panel_data_service": MagicMock(
                    async_unload=AsyncMock()
                ),
                "appliance_manager": MagicMock(),
            }
        )
        hass.data[DOMAIN] = domain_data
        for service in integration._REGISTERED_SERVICES:
            hass.services.registered.add((DOMAIN, service))
        return hass

    def setUp(self) -> None:
        # async_unload_entry imports the appliance manager lazily.
        stub = _stub_module(
            "kce_lifecycle_test.appliance_manager",
            get_appliance_manager=lambda hass: None,
        )
        self.addCleanup(sys.modules.pop, stub.__name__, None)
        self.remove_panel = MagicMock()
        self.remove_js = MagicMock()
        integration.async_remove_panel = self.remove_panel
        integration.remove_extra_js_url = self.remove_js

    def test_unload_one_of_two_entries_keeps_shared_registrations(self) -> None:
        hass = self._hass_with_entries(["entry1", "entry2"])
        entry = MagicMock(entry_id="entry1", title="One")
        self.assertTrue(asyncio.run(integration.async_unload_entry(hass, entry)))
        self.assertNotIn("entry1", hass.data[DOMAIN])
        self.assertEqual(
            len(hass.services.registered), len(integration._REGISTERED_SERVICES)
        )
        self.remove_panel.assert_not_called()
        hass.data[DOMAIN]["panel_data_service"].async_unload.assert_not_called()

    def test_unload_last_entry_tears_down_shared_registrations(self) -> None:
        hass = self._hass_with_entries(["entry1"])
        panel_service = hass.data[DOMAIN]["panel_data_service"]
        entry = MagicMock(entry_id="entry1", title="One")
        self.assertTrue(asyncio.run(integration.async_unload_entry(hass, entry)))
        self.assertEqual(hass.services.registered, set())
        self.remove_panel.assert_called_once_with(hass, "kitchen-cooking")
        self.remove_js.assert_called_once()
        panel_service.async_unload.assert_awaited_once_with()
        self.assertNotIn("panel_data_service", hass.data[DOMAIN])
        self.assertNotIn("appliance_manager", hass.data[DOMAIN])
        self.assertFalse(hass.data[DOMAIN]["panel_registered"])
        # Views/static paths cannot be unregistered; their once-only
        # guards must survive so a later setup does not duplicate them.
        self.assertTrue(hass.data[DOMAIN]["api_registered"])
        self.assertTrue(hass.data[DOMAIN]["static_path_registered"])


if __name__ == "__main__":
    unittest.main()
