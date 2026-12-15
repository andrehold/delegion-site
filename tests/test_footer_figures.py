import unittest

from helpers import ROOT

S = "This page was built by Delegion: 20 issues, 21 million tokens, with a person on the hard calls."


class FooterFigures(unittest.TestCase):
    def test_footer_sentence(self):
        for page in ["index", "governance", "impressum", "datenschutz"]:
            html = (ROOT / f"{page}.html").read_text()
            assert S in html, page
            assert "335 minutes" not in html and "14 issues" not in html, page
