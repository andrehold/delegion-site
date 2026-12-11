import re
import unittest

from helpers import ROOT, _read, css


class HowBoard(unittest.TestCase):
    html = _read("index.html")

    def test_scrollbar_hidden(self):
        self.assertIn("scrollbar-width: none", css())
        self.assertIn("::-webkit-scrollbar", css())

    def test_scroller_and_buttons(self):
        self.assertRegex(self.html, r'class="board-scroll" tabindex="0" role="region" aria-label="[^"]+"')
        for label in ("Previous stages", "Next stages"):
            self.assertRegex(self.html, r'<button type="button" class="board-\w+" aria-label="%s" hidden>' % label)

    def test_no_inline_handlers(self):
        self.assertIsNone(re.search(r"<[^>]*\son\w+\s*=", self.html))

    def test_fade_file(self):
        self.assertIn("board-fade.svg", css())
        self.assertTrue((ROOT / "board-fade.svg").exists())

    def test_reduced_motion(self):
        js = self.html.split("<script>")[-1]
        self.assertIn('matchMedia("(prefers-reduced-motion: reduce)")', js)
        self.assertIn("scrollLeft", js)
        self.assertIn('classList.toggle("more"', js)


if __name__ == "__main__":
    unittest.main()
