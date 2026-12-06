"""AI recipes: the server derives Fahrenheit from Celsius, never trusts the model's."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE = (
    ROOT / "custom_components" / "kitchen_cooking_engine" / "temperature_units.py"
)


def load_module():
    spec = importlib.util.spec_from_file_location("kce_temperature_units", MODULE)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CelsiusToFahrenheitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.convert = staticmethod(load_module().celsius_to_fahrenheit)

    def test_known_pairs(self):
        self.assertEqual(self.convert(90), 194)
        self.assertEqual(self.convert(200), 392)
        self.assertEqual(self.convert(74), 165)
        self.assertEqual(self.convert(60), 140)
        self.assertEqual(self.convert(63), 145)
        self.assertEqual(self.convert(55), 131)

    def test_none_stays_none(self):
        self.assertIsNone(self.convert(None))

    def test_rounds_to_whole_degrees(self):
        self.assertEqual(self.convert(37), 99)  # 98.6 °F
        self.assertEqual(self.convert(100), 212)


if __name__ == "__main__":
    unittest.main()
