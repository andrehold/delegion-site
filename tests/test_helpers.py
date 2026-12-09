import tempfile
import unittest
from pathlib import Path

from helpers import contrast, count, css_vars, ids, links, section_text, visible_text


class HelpersTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.html = str(Path(self.dir.name, "page.html"))
        Path(self.html).write_text(
            '<html><head><style>p{color:red}</style></head><body>'
            '<a href="#a">Go  there</a>'
            '<section id="a"><h2>Hi</h2>\n <p>there</p></section>'
            '<script>var x = 1;</script></body></html>'
        )
        self.css = str(Path(self.dir.name, "s.css"))
        Path(self.css).write_text(":root{ --brand: #5b8cff; --ground:#070b14 }\nbody{--not-root: 1}")

    def tearDown(self):
        self.dir.cleanup()

    def test_contrast_black_white(self):
        self.assertEqual(round(contrast("#000000", "#ffffff"), 1), 21.0)

    def test_contrast_same_colour(self):
        self.assertEqual(round(contrast("#5b8cff", "#5b8cff"), 1), 1.0)

    def test_section_text(self):
        self.assertEqual(section_text("a", self.html), "Hi there")

    def test_visible_text_skips_script_and_style(self):
        self.assertEqual(visible_text(self.html), "Go there Hi there")

    def test_ids(self):
        self.assertEqual(ids(self.html), {"a"})

    def test_links(self):
        self.assertEqual(links(self.html), [("#a", "Go there")])

    def test_count(self):
        self.assertEqual(count("section", self.html), 1)

    def test_css_vars_root_only(self):
        self.assertEqual(css_vars(self.css), {"--brand": "#5b8cff", "--ground": "#070b14"})


if __name__ == "__main__":
    unittest.main()
