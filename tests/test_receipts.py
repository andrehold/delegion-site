import re
import unittest

from helpers import contrast, count, css, css_vars, section_text


class ReceiptTests(unittest.TestCase):
    def test_text(self):
        t = section_text("return")
        for s in ["You pay for what a change needs.", "Each request leaves an itemised receipt", "Example changes. Estimates from 12 real changes to this site, at API prices. Tokens include context that is read again.",
                  "#14", "#17", "#18", "~520k tokens", "~1.1M tokens", "~930k tokens", "~$0.30", "~$0.70", "~$0.50",
                  "Total · 1 round", "Total · 3 rounds", "Total · 2 rounds", "Same team, same price."]:
            assert s in t, s
        assert t.count("not needed") == 2
        assert t.count("How were these priced?") == 1 and "How was this priced?" not in t
        assert "Three questions priced each one." in t and "Try it with:" in t

    def test_markup(self):
        assert count("details") == 0 and count("summary") == 0
        assert count("script") == 1 and count("h3") == 7
        html = open("index.html", encoding="utf-8").read()
        assert "src=" not in html[html.index("<script"):] and "<form" not in html
        assert not re.search(r"\son\w+=", html)
        assert html.count('class="dot"') == 5 and html.count('class="changes"') == 1
        tags = re.findall(r'<button[^>]*class="rc-open"[^>]*>', html)
        assert html.count('class="rc-open"') == 1 and len(tags) == 1
        for a in ['aria-expanded="false"', 'aria-controls="calc"', " hidden"]:
            assert a in tags[0], a
        t = section_text("return").lower()
        assert "http" not in t
        for w in ["replace a developer", "replace people", "fewer people"]:
            assert w not in t, w

    def test_css(self):
        c = css()
        for s in [".receipts", ".chip-opus"]:
            assert s in c, s
        assert re.search(r"\.rc-open\s*\{[^}]*min-height:\s*44px", c)
        for cls, v in [("rc-low", "--p-muted"), ("rc-medium", "--p-changes"), ("rc-high", "--p-human")]:
            assert re.search(r"\." + cls + r"\s*\{[^}]*var\(" + v + r"\)", c), cls
        assert re.search(r"\.chip-opus\s*\{[^}]*var\(--brand-ink\)", c)
        rules = c[c.index(".receipts-wrap"):c.index("@media (max-width: 56rem) { .receipts")]
        assert not re.search(r"#[0-9a-fA-F]{3,6}\b", rules.replace("#0b1120", ""))

    def test_faint_contrast(self):
        assert contrast(css_vars()["--p-faint"], "#0b1120") >= 4.5
