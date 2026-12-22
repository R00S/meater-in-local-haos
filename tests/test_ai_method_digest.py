"""A2: the catalogued technique for cut × method reaches the detail prompt."""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE_PATH = (
    ROOT / "custom_components" / "kitchen_cooking_engine" / "ai_method_digest.py"
)
_spec = importlib.util.spec_from_file_location("ai_method_digest_under_test", MODULE_PATH)
digest_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(digest_module)

MAX_DIGEST_CHARS = digest_module.MAX_DIGEST_CHARS
leaf_index = digest_module.leaf_index
method_digest = digest_module.method_digest
method_digest_directive = digest_module.method_digest_directive


class LeafIndexTests(unittest.TestCase):
    def test_index_points_at_the_leaves(self):
        index = leaf_index()
        self.assertIn(("pork_chop", "grill"), index)
        self.assertTrue(index[("pork_chop", "grill")].name == "pork_chop-grill.md")


class DigestTests(unittest.TestCase):
    def test_real_leaf_gives_researched_temperatures(self):
        # pork_chop-grill was rebuilt on 2026-12-21 in the new leaf format. Its first
        # printed figure is 145 °F / 63 °C (Hungry Huy); the old adapted 62 °C record
        # was removed because the source does not print it.
        digest = method_digest("pork_chop", "grill")
        self.assertIn("63", digest)
        self.assertIn("°C", digest)
        self.assertLessEqual(len(digest), MAX_DIGEST_CHARS)

    def test_evidence_table_leaf_gives_printed_figures_only(self):
        digest = method_digest("pork_chop", "grill")
        self.assertIn("145 °F / 63 °C", digest)
        self.assertIn("DadCooksDinner", digest)
        # Records that print no figure, and earlier-pass readings, stay out.
        self.assertNotIn("not printed", digest.lower())
        self.assertNotIn("not stated", digest.lower())

    def test_consensus_leaf_gives_published_core_temperatures(self):
        digest = method_digest("goose_leg", "braise")
        self.assertIn("80–85 °C", digest)
        self.assertTrue(any(line.startswith("Source:") for line in digest.splitlines()))
        self.assertLessEqual(len(digest), MAX_DIGEST_CHARS)

    def test_source_line_is_clean(self):
        digest = method_digest("pork_chop", "grill")
        source = [line for line in digest.splitlines() if line.startswith("Source:")]
        self.assertEqual(len(source), 1)
        self.assertIn("madensverden", source[0].lower())
        self.assertNotIn("**", source[0])
        self.assertNotIn("fetched", source[0].lower())
        self.assertLessEqual(len(source[0]), 120)

    def test_unknown_pair_gives_nothing(self):
        self.assertEqual(method_digest("no_such_cut", "grill"), "")
        self.assertEqual(method_digest("pork_chop", "no_such_method"), "")


class DirectiveTests(unittest.TestCase):
    def test_directive_carries_the_digest_and_the_rule(self):
        directive = method_digest_directive(
            {"slug": "pork_chop", "methods": ["grill"], "method": "grill"}
        )
        self.assertIn("pork_chop × grill", directive)
        self.assertIn("°C", directive)
        self.assertIn("do not invent temperatures", directive)

    def test_no_cut_no_text(self):
        self.assertEqual(method_digest_directive(None), "")
        self.assertEqual(method_digest_directive({"slug": "no_such_cut", "methods": ["grill"]}), "")

    def test_builder_uses_it_after_the_cut_directive(self):
        source = (
            ROOT / "custom_components" / "kitchen_cooking_engine" / "ai_recipe_builder.py"
        ).read_text(encoding="utf-8")
        self.assertIn("from .ai_method_digest import method_digest_directive", source)
        self.assertIn("cut_directive += method_digest_directive(cut_context)", source)


if __name__ == "__main__":
    unittest.main()
