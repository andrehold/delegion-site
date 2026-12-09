import re
import unittest

from helpers import ROOT, contrast, css, css_vars, section_text

AGENTS = ("Intake", "Spec writer", "Builder", "Gate", "Code", "Security", "UX", "UI reviewer", "Approver", "Merge gate")


class Floor(unittest.TestCase):
    def test_text(self):
        t = section_text("top")
        for s in ("Planning", "Build", "Review", "Release", *AGENTS, "4 in flight", "2 agents working",
                  "Choose default language", "YOUR CALL", "sample data"):
            self.assertIn(s, t)

    def test_aside_a11y_and_markers(self):
        h = (ROOT / "index.html").read_text()
        m = re.search(r'<aside class="floor" role="img" aria-label="([^"]+)">(.*?)</aside>', h, re.S)
        self.assertTrue(m)
        for bad in ("<h3", 'class="dot"', 'class="changes"', "card human"):
            self.assertNotIn(bad, m.group(2))

    def test_motion_css(self):
        c = css()
        self.assertIn("@keyframes", c)
        self.assertRegex(c, r"prefers-reduced-motion: reduce\) \{ \.floor[^}]*animation: none")

    def test_two_working_per_phase(self):
        h = (ROOT / "index.html").read_text()
        on = {k: h.count('class="on %s"' % k) for k in ("wa", "wb", "wc", "wd", "we")}
        # windows: a 0-50, b 0-25, c 25-50+75-100, d 50-75, e 75-100
        self.assertEqual((on["wa"] + on["wb"], on["wa"] + on["wc"], on["wd"], on["we"] + on["wc"]), (2, 2, 2, 2))

    def test_only_vars(self):
        for sel, body in re.findall(r"(\.floor[^{]*)\{([^}]*)\}", css()):
            if "rgba" in body and "box-shadow" not in body and "border:" not in body:
                self.fail(sel)
            self.assertNotRegex(body.replace("rgba(91,140,255,.35)", ""), r"#[0-9a-fA-F]{3,6}\b", sel)

    def test_contrast(self):
        v = css_vars()
        for fg in ("--p-muted", "--p-faint"):
            for bg in ("--p-ground", "--p-panel"):
                self.assertGreaterEqual(contrast(v[fg], v[bg]), 4.5)
        self.assertGreaterEqual(contrast(v["--p-human"], v["--p-panel"]), 4.5)


if __name__ == "__main__":
    unittest.main()
