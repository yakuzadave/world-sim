import unittest
from story_router import route, DEMO_GRAPH, condition_met

class RouterTests(unittest.TestCase):
    def test_route_seed(self):
        r = route(DEMO_GRAPH, "toll_gate", seed=7)
        self.assertTrue(r["path"]); self.assertTrue(r["events"])
    def test_conditions(self):
        state = {"clocks": {"heat": 3}, "discoveredIds": ["fact.x"],
                 "standing": {"faction.a": 2}, "resources": {"focus": 4}}
        self.assertTrue(condition_met({"kind":"clock_at_least","clock":"heat","value":3}, state))
        self.assertTrue(condition_met({"kind":"fact_discovered","factId":"fact.x"}, state))
        self.assertFalse(condition_met({"kind":"standing_at_least","factionId":"faction.a","value":5}, state))

if __name__ == "__main__":
    unittest.main()
