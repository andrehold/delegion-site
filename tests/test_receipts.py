import re
import unittest

from helpers import contrast, count, css, section_text


class ReceiptTests(unittest.TestCase):
    def test_text(self):
        t = section_text("return")
        for s in ["You pay for what a change needs.", "Each request leaves an itemised receipt", "sample data", "#14", "#17", "#18",
                  "$0.30", "$0.89", "$0.44", "Total · 1 rounds", "Total · 3 rounds", "Total · 2 rounds"]:
            assert s in t, s
        assert t.count("not needed") == 2
        assert t.count("How was this priced?") == 3

    def test_markup(self):
        assert count("details") == 3 and count("summary") == 3
        assert count("script") == 0 and count("h3") == 7

    def test_css(self):
        c = css()
        for s in [".receipts", ".chip-opus", "min-height: 44px"]:
            assert s in c, s
        for cls, v in [("rc-low", "--p-muted"), ("rc-medium", "--p-changes"), ("rc-high", "--p-human")]:
            assert re.search(r"\." + cls + r"\s*\{[^}]*var\(" + v + r"\)", c), cls
        assert re.search(r"\.chip-opus\s*\{[^}]*var\(--brand-ink\)", c)
        rules = c[c.index(".receipts-wrap"):c.index("@media (max-width: 56rem) { .receipts")]
        assert not re.search(r"#[0-9a-fA-F]{3,6}\b", rules.replace("#0b1120", ""))

    def test_faint_contrast(self):
        assert contrast("#7a858d", "#0b1120") >= 4.5
