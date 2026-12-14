import json
import re
import unittest

from helpers import ROOT

HTML = (ROOT / "index.html").read_text(encoding="utf-8")
# The design doc does not list these; pinned to the page as it stands.
TOKENS = {"Intake": 75, "Spec": 55, "Build": 135, "Code review": 60, "UI review": 70, "Security review": 70, "Approval": 125}
COST = "var cost = (0.1 + 0.2 * s.rounds).toFixed(2)"


class CalculatorPinTests(unittest.TestCase):
    def test_token_table(self):
        m = re.search(r"var T = (\{[^}]*\});", HTML)
        self.assertIsNotNone(m)
        self.assertEqual(json.loads(m.group(1)), TOKENS)

    def test_cost_formula(self):
        self.assertIn(COST, HTML)
