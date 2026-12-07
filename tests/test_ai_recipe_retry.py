"""A rate limit is a window, not a hiccup.

Groq's free tier allows 8 000 tokens per minute, and one recipe generation asks
for more than that. The old backoff (2+4+8 s) never left the window, so every
retry failed again and the agent was given up on. These tests pin how the
provider's own retry-after is read.

The builder itself pulls Home Assistant in, so the function is taken from the
shipped source by AST and executed on its own: the code under test is still the
real one, not a copy.
"""

from __future__ import annotations

import ast
import re
import typing
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "custom_components" / "kitchen_cooking_engine" / "ai_recipe_builder.py"


def _load_retry_after():
    tree = ast.parse(BUILDER.read_text(encoding="utf-8"))
    func = next(
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == "_retry_after_seconds"
    )
    namespace = {"re": re, "Optional": typing.Optional}
    exec(compile(ast.Module(body=[func], type_ignores=[]), str(BUILDER), "exec"), namespace)
    loaded = namespace["_retry_after_seconds"]
    return getattr(loaded, "__func__", loaded)


retry_after_seconds = _load_retry_after()


class RetryAfterTests(unittest.TestCase):
    def test_reads_plain_seconds(self):
        self.assertEqual(retry_after_seconds("retry after 34"), 34.0)

    def test_reads_header_form(self):
        self.assertEqual(retry_after_seconds("429: Retry-After: 12"), 12.0)

    def test_reads_when_wrapped_in_prose(self):
        text = (
            "Error code: 429 - Rate limit reached for model openai/gpt-oss-120b. "
            "Please try again in 7.5s. retry after 7.5"
        )
        self.assertEqual(retry_after_seconds(text), 7.5)

    def test_reads_groqs_own_phrasing(self):
        text = (
            "Error code: 429 - Rate limit reached for model openai/gpt-oss-120b "
            "on tokens per minute. Please try again in 7.5s."
        )
        self.assertEqual(retry_after_seconds(text), 7.5)

    def test_nothing_is_invented_when_the_provider_is_silent(self):
        self.assertIsNone(retry_after_seconds("429 Too Many Requests"))

    def test_absurd_values_are_ignored(self):
        self.assertIsNone(retry_after_seconds("retry after 0"))
        self.assertIsNone(retry_after_seconds("retry after 99999"))

    def test_the_wait_is_capped_below_the_minute_window(self):
        # A provider may ask for 34 s; the code must never wait unbounded.
        source = BUILDER.read_text(encoding="utf-8")
        self.assertIn("_MAX_RETRY_WAIT = 60", source)
        self.assertIn("_RETRY_BUDGET = 75", source)


if __name__ == "__main__":
    unittest.main()
