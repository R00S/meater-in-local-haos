"""Temperature conversion owned by the server, not by the AI model.

Last Updated: 04 Dec 2026, 20:05 CET
Last Change: v0.10.6.1 - derive Fahrenheit from Celsius for AI recipes
"""

from __future__ import annotations

from typing import Optional


def celsius_to_fahrenheit(celsius: Optional[int]) -> Optional[int]:
    """Convert Celsius to Fahrenheit, rounded to the nearest whole degree.

    AI recipes are parsed with this instead of trusting the model's
    Fahrenheit: asked for 90 °C and 392 °F in the same object, the model
    copied the example's 392 °F (which is 200 °C) into a 90 °C phase, and
    the panel showed "90°C (392°F)".
    """
    if celsius is None:
        return None
    return int(round(celsius * 9 / 5 + 32))
