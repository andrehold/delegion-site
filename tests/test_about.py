import unittest

from helpers import count, links, section_text


class TestAbout(unittest.TestCase):
    def test_about(self):
        t = section_text("about")
        for s in ["André Holdschick", "Head of Data Science", "€320k", "five"]:
            assert s in t

    def test_contact_links(self):
        assert ("mailto:andre@delegion.de", "andre@delegion.de") in links()
        assert ("https://www.linkedin.com/in/andre-holdschick-7981a915/", "LinkedIn") in links()

    def test_no_form(self):
        assert count("form") == 0
