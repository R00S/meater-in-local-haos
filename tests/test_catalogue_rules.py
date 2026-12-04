"""The rules from D/E that every slice follows (plan §2.14)."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
GENERATOR = COMPONENT / "generate_frontend_data.py"


class OneOwnerPerFactTests(unittest.TestCase):
    def test_no_python_module_owns_cooking_data(self):
        """D2/D4: temperatures and methods live in the markdown files."""
        offenders = []
        data_names = re.compile(r"^\s*[A-Z][A-Z0-9_]*(TEMPERATURES|DONENESS|METHODS|CUTS)\s*=")
        for path in COMPONENT.glob("*.py"):
            if path.name == "const.py":
                # const.py is the integration's own settings, not catalogue data
                continue
            text = path.read_text(encoding="utf-8")
            for line in text.splitlines():
                if data_names.match(line) and "{" in line:
                    offenders.append(f"{path.name}: {line.strip()[:80]}")
        self.assertEqual(offenders, [], "cooking data found in Python: " + "; ".join(offenders))

    def test_every_cuisine_row_sits_under_a_section(self):
        """E3: a row outside an ingredient section gets no `cat` and vanishes."""
        problems = []
        for path in sorted((COMPONENT / "www" / "cuisines").glob("*.md")):
            section = None
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                stripped = line.strip()
                if stripped.startswith("## "):
                    section = stripped[3:].strip().lower()
                    continue
                if stripped.startswith("- {") and stripped.endswith("}"):
                    if not section or section == "research notes":
                        problems.append(f"{path.name}:{number} row outside an ingredient section")
        self.assertEqual(problems, [])

    def test_generated_constants_are_emitted_by_the_generator(self):
        """D3: the panel is a build artifact over generated constants."""
        source = GENERATOR.read_text(encoding="utf-8")
        for constant in (
            "AI_CUISINE_INGREDIENTS",
            "AI_CUISINE_DISH_CUTS",
            "AI_CUISINE_OCCASIONS",
            "OCCASION_WINDOWS",
        ):
            self.assertIn(f"const {constant}", source, constant)


if __name__ == "__main__":
    unittest.main()
