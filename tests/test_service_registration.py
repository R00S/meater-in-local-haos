"""Every service advertised in services.yaml must actually be registered.

Regression test: appliance_power_off and appliance_start were defined in
services.yaml and const.py, and the sensor methods existed, but the services
were never registered, so calling them failed.
"""

from __future__ import annotations

import ast
import re
import unittest
from pathlib import Path


COMPONENT = (
    Path(__file__).resolve().parents[1]
    / "custom_components"
    / "kitchen_cooking_engine"
)


def _service_constants() -> dict[str, str]:
    tree = ast.parse((COMPONENT / "const.py").read_text(encoding="utf-8"))
    constants: dict[str, str] = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if (
            isinstance(target, ast.Name)
            and target.id.startswith("SERVICE_")
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            constants[target.id] = node.value.value
    return constants


def _advertised_services() -> set[str]:
    text = (COMPONENT / "services.yaml").read_text(encoding="utf-8")
    return set(re.findall(r"^([a-z][a-z0-9_]*):\s*$", text, re.MULTILINE))


def _registered_service_constants() -> set[str]:
    tree = ast.parse((COMPONENT / "__init__.py").read_text(encoding="utf-8"))
    registered: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if (
            isinstance(func, ast.Attribute)
            and func.attr == "async_register"
            and len(node.args) >= 2
            and isinstance(node.args[1], ast.Name)
            and node.args[1].id.startswith("SERVICE_")
        ):
            registered.add(node.args[1].id)
    return registered


class ServiceRegistrationTests(unittest.TestCase):
    def test_every_advertised_service_is_registered(self) -> None:
        constants = _service_constants()
        registered = {
            constants[name] for name in _registered_service_constants()
        }
        self.assertEqual(_advertised_services(), registered)


if __name__ == "__main__":
    unittest.main()
