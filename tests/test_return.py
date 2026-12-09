import unittest

from helpers import section_text, visible_text


class ReturnTests(unittest.TestCase):
    def test_numbers(self):
        for s in ["Under $0.50", "18 min", "between 9 and 38 minutes", "82", "78", "1 rejected", "3 in progress", "as of 8 Dec 2026"]:
            assert s in section_text("return"), s

    def test_capacity_line(self):
        assert "The work we used to need a full-time developer for now runs on a $20 subscription." in section_text("return")

    def test_no_replacement_framing(self):
        for s in ["replaced a", "replace a developer", "replace people", "fewer people", "headcount cut"]:
            assert s not in visible_text().lower(), s
