import unittest

from helpers import ROOT, ids, links, css, css_vars, contrast, count, visible_text


class Skeleton(unittest.TestCase):
    def test_sections_exist(self):
        assert {"top", "how", "control", "return", "pattern", "about", "contact"} <= ids()

    def test_nav_links(self):
        for pair in [("#how", "How it works"), ("#control", "Downside protection"), ("#return", "The return"),
                     ("#about", "About"), ("#contact", "Get in touch")]:
            assert pair in links()

    def test_skip_link(self):
        assert links()[0][0] == "#top"

    def test_tokens(self):
        v = css_vars()
        assert (v["--ground"], v["--ink"], v["--muted"], v["--brand"], v["--brand-ink"]) == (
            "#070b14", "#eef2ff", "#a3acc2", "#5b8cff", "#070b14")
        assert v["--p-live"] == "#c8ff00"

    def test_contrast_aa(self):
        v = css_vars()
        for fg in ("--ink", "--muted", "--brand"):
            assert contrast(v[fg], v["--ground"]) >= 4.5
        assert contrast(v["--brand-ink"], v["--brand"]) >= 4.5

    def test_fonts_self_hosted(self):
        c = css()
        assert c.count("@font-face") >= 2
        assert "url(fonts/" in c.replace('"', "").replace("'", "")
        assert "font-display: swap" in c

    def test_focus_visible(self):
        assert ":focus-visible" in css()

    def test_nav_wraps(self):
        assert "flex-wrap: wrap" in css()

    def test_one_h1(self):
        assert count("h1") <= 1

    def test_no_placeholders(self):
        # Every merge to main goes live, so no page may carry a [PLACEHOLDER] or generator sample data.
        for page in ROOT.glob("*.html"):
            text = visible_text(page.name)
            for sample in ("[", "Muster", "Beispielfirma"):
                assert sample not in text, f"{page.name}: {sample}"

    def test_legal_pages(self):
        for page in ("impressum.html", "datenschutz.html"):
            for s in ("André Holdschick", "Kreuzstraße 13", "04103 Leipzig", "andre@delegion.de"):
                assert s in visible_text(page)
        assert ("impressum.html", "Impressum") in links()
        assert ("datenschutz.html", "Datenschutz") in links()

    def test_footer(self):
        assert "This page was built by Delegion" in visible_text()
