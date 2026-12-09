import unittest

from helpers import count, links, section_text


class TestHero(unittest.TestCase):
    def test_h1(self):
        assert count("h1") == 1 and "Delegate the backlog." in section_text("top")

    def test_copy(self):
        t = section_text("top")
        for s in ["An autonomous software team · built by André Holdschick", "eight AI agents", "AI should make your team more capable, not bigger."]:
            assert s in t

    def test_track_record(self):
        t = section_text("top")
        for s in ["78", "changes shipped in six weeks", "18 min", "typical time from issue to merged code", "$20", "a month to run it"]:
            assert s in t

    def test_ctas(self):
        assert ("#how", "See it run") in links() and ("#contact", "Get in touch") in links()
