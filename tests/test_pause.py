import re
import unittest

from helpers import ROOT, count, css


class Pause(unittest.TestCase):
    def test_button(self):
        h = (ROOT / "index.html").read_text()
        top = re.search(r'<section[^>]*id="top".*?</section>', h, re.S).group(0)
        self.assertEqual(len(re.findall(r'<button type="button" class="pause" aria-pressed="false" hidden>Pause animation</button>', top)), 1)
        self.assertEqual(count("script"), 1)
        self.assertIsNone(re.search(r"<[^>]+\son\w+=", h))
        self.assertIn('classList.toggle("paused")', h)
        self.assertIn("aria-pressed", h)

    def test_css(self):
        c = css()
        self.assertRegex(c, r"\.paused[^{]*\{[^}]*animation-play-state: paused")
        self.assertRegex(c, r"\.pause \{[^}]*min-height: 44px")
