import re
import unittest

from helpers import ROOT, css


class HowMotion(unittest.TestCase):
    def test_existing_markers_unchanged(self):
        h = (ROOT / "index.html").read_text()
        self.assertEqual(h.count('class="dot"'), 5)
        self.assertEqual(h.count('class="changes"'), 1)
        self.assertEqual(h.count("card human"), 1)

    def test_runner_is_decorative(self):
        self.assertRegex((ROOT / "index.html").read_text(), r'class="card runner" aria-hidden="true"')

    def test_css(self):
        c = css()
        self.assertIn("@keyframes", c)
        self.assertRegex(c, r"prefers-reduced-motion: reduce\)\s*\{\s*\.runner\s*\{\s*display:\s*none")
        self.assertNotIn("http", c)


if __name__ == "__main__":
    unittest.main()
