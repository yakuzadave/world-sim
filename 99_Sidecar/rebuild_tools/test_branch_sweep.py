import unittest

from branch_sweep import (armed_state, describe_condition, face_counts,
                          render_report, sweep_all, sweep_graph)
from quest_branches import load_graphs


class BranchSweepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_all(range(1000))
        cls.graphs = load_graphs()

    def test_seven_graphs_zero_errors_counts_sum_to_seeds(self):
        self.assertEqual(self.sweep["graphs"], 7)
        self.assertEqual(self.sweep["errors"], [])
        for result in self.sweep["results"].values():
            for label in ("baseline", "armed"):
                self.assertEqual(sum(result[label]["counts"].values()), 1000)

    def test_face_counts_sum_to_twenty(self):
        for graph in self.graphs.values():
            self.assertEqual(sum(face_counts(graph).values()), 20)

    def test_clean_win_unreachable_in_two_graphs_both_states(self):
        for name in ("forged_debts", "privilege_bypass"):
            result = self.sweep["results"][name]
            self.assertEqual(result["faces"].get("strong_success", 0), 0)
            self.assertIn("clean_win", result["baseline"]["unreached"])
            self.assertIn("clean_win", result["armed"]["unreached"])

    def test_escalation_baseline_only_privilege_bypass(self):
        for name, result in self.sweep["results"].items():
            if name == "privilege_bypass":
                self.assertGreater(result["baseline"]["counts"]["escalation"], 0)
            else:
                self.assertIn("escalation", result["baseline"]["unreached"])

    def test_armed_escalation_takes_failure_share_every_graph(self):
        for result in self.sweep["results"].values():
            self.assertGreater(result["armed"]["counts"]["escalation"], 0)
            self.assertNotIn("escalation", result["armed"]["unreached"])

    def test_empirical_shares_track_face_counts(self):
        for result in self.sweep["results"].values():
            faces = result["faces"]
            armed = result["armed"]["counts"]
            self.assertAlmostEqual(armed["clean_win"] / 1000,
                                   faces.get("strong_success", 0) / 20, delta=0.03)
            self.assertAlmostEqual(armed["escalation"] / 1000,
                                   faces["failure"] / 20, delta=0.03)

    def test_armed_state_satisfies_each_condition_kind(self):
        state = armed_state(self.graphs["bribery_ledger"])
        self.assertIn("fact.kel_the_unsigned", state["discoveredIds"])
        state = armed_state(self.graphs["the_unweighed_ash"])
        self.assertEqual(state["standing"]["faction.bone_dust_reclaimers"], 1)
        state = armed_state(self.graphs["managed_water"])
        self.assertEqual(state["resources"]["focus"], 2)
        state = armed_state(self.graphs["furnace_negligence"])
        self.assertEqual(state["clocks"]["toxicity"], 3)

    def test_report_draft_and_names_unreachable(self):
        report = render_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("clean_win is structurally unreachable", report)
        self.assertNotIn("\u2014", report)

    def test_describe_condition_all_kinds(self):
        self.assertIn("heat at least 3", describe_condition(
            {"kind": "clock_at_least", "clock": "heat", "value": 3}))
        self.assertIn("discovered", describe_condition(
            {"kind": "fact_discovered", "factId": "fact.x"}))
        self.assertIn("standing", describe_condition(
            {"kind": "standing_at_least", "factionId": "faction.x", "value": 1}))
        self.assertIn("resource focus", describe_condition(
            {"kind": "resource_at_least", "resource": "focus", "value": 2}))

    def test_small_seed_sweep(self):
        result = sweep_graph(self.graphs["bribery_ledger"], range(10))
        self.assertEqual(result["seeds"], 10)
        self.assertEqual(sum(result["baseline"]["counts"].values()), 10)


if __name__ == "__main__":
    unittest.main()
