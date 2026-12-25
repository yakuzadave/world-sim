import unittest
from campaign_state import new_state, apply_event

class StateTests(unittest.TestCase):
    def test_apply_clock_fact(self):
        s, r = apply_event(new_state(), {"id": "e1", "kind": "scene", "deltas": [
            {"kind": "clock", "clock": "heat", "amount": 3, "reason": "witnesses"},
            {"kind": "fact", "factId": "fact.x", "to": "suspected"}]})
        self.assertTrue(r["valid"]); self.assertEqual(s["clocks"]["heat"], 3)
        self.assertIn("fact.x", s["suspectedFactIds"]); self.assertEqual(s["lastEventId"], "e1")
    def test_rejected_not_applied(self):
        s, r = apply_event(new_state(), {"id": "e2", "kind": "scene", "deltas": [
            {"kind": "clock", "clock": "heat", "amount": 1}]})
        self.assertFalse(r["valid"]); self.assertEqual(s["clocks"]["heat"], 0)
        self.assertEqual(s["eventLog"], [])
    def test_crisis_reset(self):
        s = new_state(); s["clocks"]["heat"] = 9
        s, r = apply_event(s, {"id": "e3", "kind": "scene", "deltas": [
            {"kind": "clock", "clock": "heat", "amount": 1, "reason": "sweep"}]})
        self.assertEqual(s["clocks"]["heat"], 6)
    def test_discovered_clears_suspected(self):
        s = new_state(); s["suspectedFactIds"] = ["fact.x"]
        s, r = apply_event(s, {"id": "e4", "kind": "scene", "deltas": [
            {"kind": "fact", "factId": "fact.x", "to": "discovered"}]})
        self.assertIn("fact.x", s["discoveredFactIds"]); self.assertNotIn("fact.x", s["suspectedFactIds"])

if __name__ == "__main__":
    unittest.main()
