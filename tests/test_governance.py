import unittest

from helpers import contrast, css_vars, links, section_text, visible_text
from note_checks import note_problems

PAGE = "governance.html"


class GovernanceTests(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(note_problems(PAGE), [])

    def test_evidence(self):
        text = section_text("evidence", PAGE)
        self.assertEqual(text.count("8 of 12"), 2)
        for phrase in ("Delegion made to this site", "seven of them because a written rule said so", "4 went through without one"):
            self.assertIn(phrase, text)

    def test_no_old_figures(self):
        text = visible_text(PAGE)
        self.assertNotIn("47 of 82", text)
        self.assertNotIn("61 of 78", text)

    def test_paper_contrast(self):
        v = css_vars()
        for fg in ("--ground", "--paper-muted"):
            self.assertGreaterEqual(contrast(v[fg], v["--ink"]), 4.5, fg)

    def test_links(self):
        self.assertIn((PAGE, "Field note: Give every agent a mandate"), links())


if __name__ == "__main__":
    unittest.main()
