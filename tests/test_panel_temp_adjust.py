"""Regression test for the Android "Done adjusting reverts the target temperature" bug.

The setup form's _toggleTempAdjust() used to clear _customTargetTempC when the
adjustment panel was closed with "Done adjusting". This extracts the real method
from panel-class-template.js and runs it under node with a fake panel object.
"""
from pathlib import Path
import re
import subprocess

TEMPLATE = (
    Path(__file__).resolve().parent.parent
    / "custom_components"
    / "kitchen_cooking_engine"
    / "www"
    / "panel-class-template.js"
).read_text(encoding="utf-8")


def _extract_toggle_method(text: str) -> str:
    start = text.index("  _toggleTempAdjust() {")
    end = text.index("  _updateCustomTemp(", start)
    return text[start:end]


def test_done_adjusting_keeps_the_adjusted_temperature():
    method = _extract_toggle_method(TEMPLATE)
    script = f"""
const panel = {{
  _showTempAdjust: false,
  _customTargetTempC: null,
  _selectedDoneness: 'medium_rare',
  _getTargetTempForDoneness: () => ({{ c: 54 }}),
}};
const _toggleTempAdjust = function() {{
{method.split('{', 1)[1].rsplit('}', 1)[0]}
}};
// Open the adjustment panel: initialised to the doneness default.
_toggleTempAdjust.call(panel);
if (panel._showTempAdjust !== true || panel._customTargetTempC !== 54) {{
  throw new Error('opening adjust did not initialise to 54: ' + JSON.stringify(panel));
}}
// User adjusts to 62 and taps "Done adjusting" (closes the panel).
panel._customTargetTempC = 62;
_toggleTempAdjust.call(panel);
if (panel._showTempAdjust !== false) {{
  throw new Error('Done adjusting did not close the panel');
}}
if (panel._customTargetTempC !== 62) {{
  throw new Error('Done adjusting reverted the adjusted temperature: ' + panel._customTargetTempC);
}}
// Opening the panel again keeps the adjusted value.
_toggleTempAdjust.call(panel);
if (panel._customTargetTempC !== 62) {{
  throw new Error('reopening adjust lost the adjusted temperature: ' + panel._customTargetTempC);
}}
console.log('OK');
"""
    result = subprocess.run(
        ["node", "-e", script], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr or result.stdout
    assert result.stdout.strip() == "OK"
