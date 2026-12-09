import re
import unittest

from helpers import ROOT, css, section_text


class TestHow(unittest.TestCase):
    def test_stages_named(self):
        t = section_text("how").lower()
        for s in ["intake", "spec", "build", "check", "review", "approv"]:
            assert s in t

    def test_board_columns(self):
        t = section_text("how")
        for col in ["Intake", "Spec", "Build", "Review", "Approve", "Needs you", "Done", "sample data"]:
            assert col in t

    def test_board_headings_and_markers(self):
        h = (ROOT / "index.html").read_text()
        assert re.findall(r"<h3>(.*?)</h3>", h) == ["Intake", "Spec", "Build", "Review", "Approve", "Needs you", "Done"]
        assert h.count('class="dot"') == 5 and h.count('class="changes"') == 1 and h.count("card human") == 1

    def test_board_scrolls_in_its_box(self):
        assert 'class="board-scroll"' in (ROOT / "index.html").read_text()
        assert re.search(r"\.board-scroll\s*\{[^}]*overflow-x:\s*auto", css())

    def test_reduced_motion(self):
        if "@keyframes" in css():
            assert "prefers-reduced-motion" in css()
