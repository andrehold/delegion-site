import re
import unittest

from helpers import ROOT

HTML = (ROOT / "index.html").read_text(encoding="utf-8")
PER_RUN, PER_ROUND = 255, 195


def tokens(t):
    return f"~{(t + 5) // 10 * 10}k tokens" if t < 995 else f"~{(t + 50) // 100 / 10}M tokens"


class CalculatorTests(unittest.TestCase):
    def test_static_receipts_match_formula(self):
        arts = re.findall(r'<article class="receipt" data-risk="(\w+)" data-ui="(\d)" data-sec="(\d)" data-rounds="(\d)">(.*?)</article>', HTML, re.S)
        assert [a[:4] for a in arts] == [("low", "1", "0", "1"), ("medium", "1", "0", "3"), ("high", "1", "1", "2")]
        for (risk, ui, sec, r, body), want in zip(arts, [("~520k tokens", "~$0.30"), ("~1.1M tokens", "~$0.70"), ("~930k tokens", "~$0.50")]):
            r = int(r)
            t = PER_RUN + r * (PER_ROUND + 70 * int(ui) + 70 * int(sec))
            assert (tokens(t), f"~${0.1 + 0.2 * r:.2f}") == want
            assert want[0] in body and want[1] in body

    def test_hidden_in_source(self):
        assert HTML.count('class="rc-open" aria-expanded="false" aria-controls="calc" hidden>') == 3
        assert '<div id="calc" class="calc" hidden>' in HTML and '<div class="rc-switch" hidden>' in HTML

    def test_panel(self):
        panel = HTML[HTML.index('<div id="calc"'):HTML.index("board-caption", HTML.index('<div id="calc"'))]
        assert "aria-pressed" in panel and 'role="status"' in panel and "<form" not in panel

    def test_script_table(self):
        js = HTML[HTML.index("<script"):]
        for n in ["75", "55", "125", "135", "60", "70"]:
            assert n in js, n
