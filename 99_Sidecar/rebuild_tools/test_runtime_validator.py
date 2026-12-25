import unittest
from runtime_validator import validate

class ValidatorTests(unittest.TestCase):
    def test_valid_clock(self):
        r = validate({"id": "e1", "kind": "scene",
                      "deltas": [{"kind": "clock", "clock": "heat", "amount": 1, "reason": "witnesses"}]},
                     {"clocks": {"heat": 2}})
        self.assertTrue(r["valid"]); self.assertEqual(r["firedThresholds"][0]["threshold"], 3)
    def test_hidden_leak(self):
        r = validate({"id": "e2", "kind": "narration", "narration": "debts are forged",
                      "hiddenFactIds": ["fact.x"]}, {"factTruths": {"fact.x": "debts are forged"}})
        self.assertFalse(r["valid"]); self.assertEqual(r["errors"][0]["code"], "hidden_leak")
    def test_clock_reason(self):
        r = validate({"id": "e3", "kind": "scene",
                      "deltas": [{"kind": "clock", "clock": "heat", "amount": 1}]})
        self.assertFalse(r["valid"])
    def test_crisis(self):
        r = validate({"id": "e4", "kind": "scene",
                      "deltas": [{"kind": "clock", "clock": "toxicity", "amount": 1, "reason": "spill"}]},
                     {"clocks": {"toxicity": 9}})
        self.assertTrue(r["valid"]); self.assertTrue(any(f["threshold"] == 10 for f in r["firedThresholds"]))

if __name__ == "__main__":
    unittest.main()
