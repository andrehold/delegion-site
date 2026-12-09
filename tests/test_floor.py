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

    def _on(self, cls, t):
        """Opacity of keyframes f-<cls> at t percent of the loop."""
        body = re.search(r"@keyframes f-%s \{(.*)\}\n" % cls[1], css()).group(1).split("\n")[0]
        for sel, op in re.findall(r"([\d., %]+)\{ opacity: (\d); \}", body):
            pts = [float(p.strip(" %")) for p in sel.split(",")]
            if len(pts) == 2 and pts[0] <= t <= pts[1]:
                return op == "1"
        self.fail((cls, t))

    def test_two_working_per_phase(self):
        h = (ROOT / "index.html").read_text()
        on = {k: h.count('class="on %s"' % k) for k in ("wa", "wb", "wc", "wd", "we")}
        for t in (0, 12, 24.9, 25, 37, 49.9, 50, 62, 74.9, 75, 87, 100):
            self.assertEqual(sum(n for k, n in on.items() if self._on(k, t)), 2, t)

    def test_still_frame(self):
        c = css()
        m = re.search(r"prefers-reduced-motion: reduce\) \{ \.floor \*.*", c)
        self.assertIn(".floor .wb, .floor .wc { opacity: 1; }", m.group(0))
        self.assertIn("i:nth-child(2) { background: var(--p-live); }", m.group(0))

    def test_only_vars(self):
        for sel, body in re.findall(r"(\.floor[^{]*)\{([^}]*)\}", css()):
            self.assertNotRegex(body, r"rgba?\(|#[0-9a-fA-F]{3,6}\b", sel)

    def test_contrast(self):
        v = css_vars()
        for fg in ("--p-muted", "--p-faint"):
            for bg in ("--p-ground", "--p-panel"):
                self.assertGreaterEqual(contrast(v[fg], v[bg]), 4.5)
        self.assertGreaterEqual(contrast(v["--p-human"], v["--p-panel"]), 4.5)


if __name__ == "__main__":
    unittest.main()
