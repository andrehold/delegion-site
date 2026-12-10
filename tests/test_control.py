import unittest

from helpers import section_text


class ControlTest(unittest.TestCase):
    def test_mandate(self):
        self.assertIn("Every agent gets a mandate: what it may do, and nothing more.", section_text("control"))

    def test_rules(self):
        t = section_text("control").lower()
        for w in ("its own work", "checks", "trusted", "andon"):
            self.assertIn(w, t)

    def test_numbers(self):
        t = section_text("control")
        for n in ("about 55%", "43 of 78", "about half", "40 of 78", "11 high", "47 medium", "24 low"):
            self.assertIn(n, t)
        for n in ("60%", "80%", "61 of 78"):
            self.assertNotIn(n, t)
