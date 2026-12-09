import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "checks"))
from site_checks import anchors, main, third_party, total_kb, wellformed  # noqa: E402


class WellformedTest(unittest.TestCase):
    def test_unclosed_div_flagged(self):
        self.assertTrue(wellformed("<div><p>x</p>"))

    def test_mismatched_tag_flagged(self):
        self.assertTrue(wellformed("<section><div></section></div>"))

    def test_void_tags_ok(self):
        self.assertFalse(wellformed('<p>a<br><img src="a.png" alt=""></p>'))


class ThirdPartyTest(unittest.TestCase):
    def test_google_fonts_link_flagged(self):
        self.assertTrue(third_party('<link rel="stylesheet" href="https://fonts.googleapis.com/css2">'))

    def test_script_src_flagged(self):
        self.assertTrue(third_party('<script src="https://cdn.example.com/x.js"></script>'))

    def test_css_url_to_other_host_flagged(self):
        self.assertTrue(third_party("@font-face{src:url(//cdn.example.com/f.woff2)}"))

    def test_css_import_flagged(self):
        self.assertTrue(third_party('@import "https://example.com/a.css";'))

    def test_local_font_ok(self):
        self.assertFalse(third_party('@font-face{src:url("fonts/a.woff2") format("woff2")}'))

    def test_outbound_anchor_ok(self):
        self.assertFalse(third_party('<a href="https://www.linkedin.com/">x</a>'))


class AnchorsTest(unittest.TestCase):
    def test_missing_anchor_flagged(self):
        self.assertTrue(anchors('<a href="#how">x</a>', Path(".")))

    def test_existing_anchor_ok(self):
        self.assertFalse(anchors('<a href="#how">x</a><section id="how"></section>', Path(".")))

    def test_missing_local_file_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(anchors('<a href="nope.html">x</a>', Path(d)))

    def test_existing_local_file_ok(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "impressum.html").write_text("<p>x</p>")
            self.assertFalse(anchors('<a href="impressum.html">x</a>', Path(d)))

    def test_mailto_and_outbound_ok(self):
        self.assertFalse(anchors('<a href="mailto:">x</a><a href="https://www.linkedin.com/">y</a>', Path(".")))


class SizeAndMainTest(unittest.TestCase):
    def test_total_kb_counts_served_files_only(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "index.html").write_bytes(b"x" * 2048)
            Path(d, "docs").mkdir()
            Path(d, "docs", "big.md").write_bytes(b"x" * 10240)
            self.assertAlmostEqual(total_kb(Path(d)), 2.0)

    def test_main_fails_over_300_kb(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "index.html").write_text("<p>x</p>")
            Path(d, "fonts").mkdir()
            Path(d, "fonts", "big.woff2").write_bytes(b"x" * 301 * 1024)
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main([d]), 1)
            self.assertIn("over the 300 KB budget", out.getvalue())

    def test_main_passes_clean_site(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "index.html").write_text('<a href="#a">x</a><main id="a"></main>')
            self.assertEqual(main([d]), 0)


if __name__ == "__main__":
    unittest.main()
