"""B4: a dish's cuts live in the cuisine file that owns the dish."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
CUISINES = COMPONENT / "www" / "cuisines"
RECIPES = COMPONENT / "www" / "recipes"

CUT_REF = re.compile(r"cuts:\s*\[([^\]]*)\]")


def cut_files():
    return {path.stem for path in RECIPES.rglob("*.md")}


class CuisineCutRefsTests(unittest.TestCase):
    def test_every_referenced_cut_exists(self):
        known = cut_files()
        refs = 0
        for path in sorted(CUISINES.glob("*.md")):
            for match in CUT_REF.finditer(path.read_text(encoding="utf-8")):
                for slug in (part.strip() for part in match.group(1).split(",")):
                    if not slug:
                        continue
                    refs += 1
                    self.assertIn(
                        slug,
                        known,
                        f"{path.name} names the cut {slug!r}, which has no cut file",
                    )
        self.assertGreater(refs, 0, "no cuisine file states a dish's cuts yet")

    def test_swedish_dishes_state_their_cuts(self):
        text = (CUISINES / "swedish.md").read_text(encoding="utf-8")
        for dish, cut in (
            ("sv_kottbullar", "ground_pork"),
            ("sv_gravlax", "salmon_fillet"),
            ("sv_sill", "baltic_herring"),
        ):
            line = next(line for line in text.splitlines() if f"id: {dish}," in line)
            self.assertIn("cuts: [", line)
            self.assertIn(cut, line)

    def test_generator_emits_the_constant_and_passes_rows_through(self):
        source = (COMPONENT / "generate_frontend_data.py").read_text(encoding="utf-8")
        self.assertIn('entry["cuts"] = cleaned', source)
        self.assertIn("const AI_CUISINE_DISH_CUTS", source)


if __name__ == "__main__":
    unittest.main()
