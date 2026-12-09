import re
import unittest

from helpers import css, section_text


class SwipeHint(unittest.TestCase):
    def test_hint_in_how(self):
        self.assertIn("Swipe to see all stages", section_text("how"))

    def test_hint_hidden_by_default_shown_in_media_query(self):
        c = css()
        self.assertRegex(c, r"\.board-hint\s*\{\s*display:\s*none")
        self.assertRegex(c, r"@media \(max-width: [\d.]+rem\)\s*\{\s*\.board-hint\s*\{\s*display:\s*block")

    def test_no_gradient(self):
        self.assertNotIn("gradient", css())
