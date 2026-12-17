"""The panel must not load LitElement from a CDN at runtime.

The generated kitchen-cooking-panel.js imports LitElement from the
bundled www/lit-element-bundle.js (the same lit-element@2.4.0 bundle
the Android app ships), so the panel works with no internet access.
"""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "custom_components" / "kitchen_cooking_engine"
GENERATOR = (COMPONENT / "generate_frontend_data.py").read_text(encoding="utf-8")
BUNDLE = COMPONENT / "www" / "lit-element-bundle.js"


class PanelOfflineBundleTests(unittest.TestCase):
    def test_generator_imports_lit_element_locally(self):
        self.assertIn('from "./lit-element-bundle.js"', GENERATOR)
        self.assertNotIn("unpkg.com", GENERATOR)
        self.assertNotIn("cdn.jsdelivr.net", GENERATOR)

    def test_bundle_is_shipped_in_www(self):
        # www/ is served whole by the panel static path, so the relative
        # import resolves next to kitchen-cooking-panel.js.
        self.assertTrue(BUNDLE.is_file())
        bundle = BUNDLE.read_text(encoding="utf-8")
        self.assertIn("LitElement", bundle)
        self.assertNotIn('from "http', bundle)
        self.assertNotIn("from 'http", bundle)

    def test_bundle_matches_the_android_copy(self):
        android_bundle = (
            ROOT / "android" / "app" / "src" / "main" / "assets"
            / "lit-element-bundle.js"
        )
        if not android_bundle.is_file():
            self.skipTest("Android assets not in this checkout")
        self.assertEqual(
            BUNDLE.read_bytes(), android_bundle.read_bytes(),
            "www and Android lit-element bundles must stay identical",
        )

    def test_generated_panel_has_no_cdn_import(self):
        panel = COMPONENT / "www" / "kitchen-cooking-panel.js"
        if not panel.is_file():
            self.skipTest("generated panel not present")
        generated = panel.read_text(encoding="utf-8")
        self.assertIn('from "./lit-element-bundle.js"', generated)
        self.assertNotIn("unpkg.com", generated)


if __name__ == "__main__":
    unittest.main()
