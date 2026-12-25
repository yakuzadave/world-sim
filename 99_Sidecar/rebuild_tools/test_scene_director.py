import json
import unittest

from scene_director import direct


class SceneDirectorTests(unittest.TestCase):
    def test_deterministic_same_seed(self):
        a = direct("location.toll_gate_17_black", heat=6, seed=7)
        b = direct("location.toll_gate_17_black", heat=6, seed=7)
        self.assertEqual(a, b)

    def test_faction_moves_and_npc_demand(self):
        packet = direct("location.toll_gate_17_black", heat=6, seed=7)
        kinds = [p["kind"] for p in packet["proposals"]]
        self.assertEqual(kinds.count("faction_move"), 2)
        self.assertIn("npc_demand", kinds)
        faction_ids = [p["factionId"] for p in packet["proposals"]
                       if p["kind"] == "faction_move"]
        self.assertEqual(faction_ids, sorted(faction_ids))

    def test_threshold_trigger_highest_met_only(self):
        packet = direct("location.toll_gate_17_black", heat=6, toxicity=3, seed=7)
        triggers = [p for p in packet["proposals"]
                    if p["kind"] == "threshold_trigger"]
        by_clock = {p["clock"]: p for p in triggers}
        self.assertEqual(by_clock["heat"]["thresholdAt"], 6)
        self.assertEqual(by_clock["heat"]["triggerId"],
                         "trigger.heat_warrant_pattern")
        self.assertEqual(by_clock["toxicity"]["thresholdAt"], 3)

    def test_no_threshold_below_three(self):
        packet = direct("location.toll_gate_17_black", heat=2, toxicity=0)
        self.assertFalse(any(p["kind"] == "threshold_trigger"
                             for p in packet["proposals"]))
        pressure = [p for p in packet["proposals"]
                    if p["kind"] == "clock_pressure"][0]
        self.assertEqual(pressure["nextThreshold"], 3)

    def test_hidden_facts_count_only(self):
        packet = direct("location.toll_gate_17_black", heat=6, seed=7)
        self.assertEqual(packet["hiddenFactCount"], 1)
        blob = json.dumps(packet).lower()
        self.assertNotIn("bribe ledger", blob)
        self.assertNotIn("hiddeninfo", blob)

    def test_unknown_location_and_bad_clock(self):
        with self.assertRaises(ValueError):
            direct("location.no_such_place")
        with self.assertRaises(ValueError):
            direct("location.toll_gate_17_black", heat=11)


if __name__ == "__main__":
    unittest.main()
