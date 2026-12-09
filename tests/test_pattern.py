import unittest

from helpers import section_text


class TestPattern(unittest.TestCase):
    def test_four_steps(self):
        t = section_text("pattern").lower()
        for s in ["mandate", "rules fixed", "logged", "signs off"]:
            assert s in t

    def test_beyond_code(self):
        t = section_text("pattern").lower()
        for s in ["go live", "monitoring", "testing", "reporting"]:
            assert s in t

    def test_thesis(self):
        assert "more capable, not bigger" in section_text("pattern")
