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
        self.assertEqual(m.count('class="log-line'), 5)
        self.assertEqual(m.count('aria-hidden="true"'), 5)
        self.assertIn("Reviewer #12 sent back: missing test.", m)
        self.assertIn('</p>\n</div>\n<div class="log">', (ROOT / "index.html").read_text())  # log is a sibling of .floor-wrap

    def test_css(self):
        c = css()
        self.assertIn("--p-changes", re.search(r"\.log-r \{[^}]*\}", c).group(0))
        self.assertRegex(c, r"prefers-reduced-motion: reduce\) \{ \.log-line \{ animation: none")

    def test_timing_matches_floor(self):
        c = css()
        self.assertEqual(len(re.findall(r"animation: l-\d 24s infinite", c)), 3)
        self.assertIn("f-s2 24s infinite", c)
        for n, p in (("1", "25"), ("2", "50"), ("3", "75")):
            self.assertIn("@keyframes l-%s { 0%%, %s.9%% {" % (n, int(p) - 1), c)
            self.assertIn(" %s%%, 100%% { max-height: 3rem" % p, c)

    def test_mobile_hides_two_oldest(self):
        self.assertRegex(css(), r"max-width: 40rem\) \{\s*\.log-line:nth-child\(-n\+2\) \{ display: none")


if __name__ == "__main__":
    unittest.main()
