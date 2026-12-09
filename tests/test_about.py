import unittest

from helpers import count, links, section_text


class TestAbout(unittest.TestCase):
    def test_about(self):
        t = section_text("about")
        for s in ["André Holdschick", "Head of Data Science", "€320k", "five"]:
            assert s in t

    def test_contact_placeholders(self):
        ls = links()
        assert any(h.startswith("mailto:") and "[EMAIL]" in t for h, t in ls)
        assert any(h.startswith("https://www.linkedin.com/") and "[LINKEDIN URL]" in t for h, t in ls)

    def test_no_form(self):
        assert count("form") == 0
