import re
import unittest

from helpers import ROOT, css, section_text


class HeroLog(unittest.TestCase):
    def test_text(self):
        t = section_text("top")
        for s in ("Intake", "Spec writer", "Builder", "Reviewer", "Approver", "sent back: missing test", "merged · 18 min"):
            self.assertIn(s, t)
        for bad in ("Bash", "SubagentHandback", "claude", "opus", "sonnet"):
            self.assertNotIn(bad, t)

    def test_markup(self):
        m = re.search(r'<div class="log">(.*?)</ul>', (ROOT / "index.html").read_text(), re.S).group(1)
        for bad in ("<h3", 'class="dot"', 'class="changes"'):
            self.assertNotIn(bad, m)
        self.assertEqual(m.count('class="log-line'), m.count('aria-hidden="true"'), 5)

    def test_css(self):
        c = css()
        self.assertIn("--p-changes", re.search(r"\.log-sent \{[^}]*\}", c).group(0))
        self.assertRegex(c, r"prefers-reduced-motion: reduce\) \{ \.log-line \{ animation: none")


if __name__ == "__main__":
    unittest.main()
