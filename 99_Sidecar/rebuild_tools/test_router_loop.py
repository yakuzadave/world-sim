import copy
import unittest

from campaign_state import new_state
from quest_branches import load_graphs
from router_loop import router_state, run_router_loop, scenes_from_route
from story_router import route


class RouterLoopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graphs = load_graphs()

    def test_seed7_bribery_success_commits_check_and_terminal(self):
        played = run_router_loop(self.graphs["bribery_ledger"], seed=7)
        result = played["result"]
        self.assertEqual(played["finalNode"], "costly_win")
        self.assertEqual(len(played["scenes"]), 2)
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["scenesCommitted"], 2)
        self.assertEqual(result["repairs"], 0)
        self.assertEqual(result["state"]["clocks"],
                         {"heat": 0, "toxicity": 0})
        self.assertEqual(
            result["state"]["eventLog"],
            ["event.router.quest_bribery_ledger.locker_swap.7",
             "event.router.quest_bribery_ledger.costly_win.7"])
        check_scene = result["results"][0]
        self.assertEqual(check_scene["check"]["roll"],
                         played["scenes"][0]["routerRoll"])
        self.assertEqual(check_scene["check"]["outcome"], "success")

    def test_failure_clock_folds_in_once_with_reason(self):
        played = run_router_loop(self.graphs["bribery_ledger"], seed=1)
        result = played["result"]
        self.assertEqual(played["scenes"][0]["routerOutcome"], "failure")
        self.assertEqual(played["route"]["proposedEvents"], 2)
        deltas = played["scenes"][0]["eventOverride"]["deltas"]
        self.assertEqual(len(deltas), 1)
        self.assertEqual(deltas[0]["clock"], "heat")
        self.assertEqual(deltas[0]["amount"], 1)
        self.assertTrue(deltas[0]["reason"])
        self.assertEqual(result["state"]["clocks"]["heat"], 1)
        self.assertEqual(played["finalNode"], "costly_win")
        self.assertIn("conditional", played["scenes"][-1]["action"])

    def test_privilege_failure_crosses_threshold_to_escalation(self):
        state = new_state()
        state["clocks"] = {"heat": 2, "toxicity": 0}
        played = run_router_loop(self.graphs["privilege_bypass"],
                                 seed=1, state=state)
        result = played["result"]
        self.assertEqual(played["finalNode"], "escalation")
        self.assertEqual(result["state"]["clocks"]["heat"], 3)
        fired = result["results"][0]["validation"]["firedThresholds"]
        self.assertIn({"clock": "heat", "threshold": 3,
                       "fiction": "complication"}, fired)
        self.assertEqual(state["clocks"]["heat"], 2)

    def test_every_graph_commits_at_seed7(self):
        for name, graph in sorted(self.graphs.items()):
            with self.subTest(graph=name):
                played = run_router_loop(graph, seed=7)
                result = played["result"]
                self.assertEqual(result["status"], "committed")
                self.assertEqual(result["repairs"], 0)
                self.assertEqual(
                    result["state"]["eventLog"],
                    [s["eventOverride"]["id"] for s in played["scenes"]])

    def test_router_state_maps_campaign_fields_without_mutation(self):
        state = new_state()
        state["discoveredFactIds"] = ["fact.kel_the_unsigned"]
        state["factionStanding"] = {"faction.bone_dust_reclaimers": 1}
        mapped = router_state(state)
        self.assertEqual(mapped["discoveredIds"],
                         ["fact.kel_the_unsigned"])
        self.assertEqual(mapped["standing"],
                         {"faction.bone_dust_reclaimers": 1})
        mapped["clocks"]["heat"] = 9
        self.assertEqual(state["clocks"]["heat"], 0)

    def test_armed_fact_condition_routes_escalation(self):
        state = new_state()
        state["discoveredFactIds"] = ["fact.kel_the_unsigned"]
        played = run_router_loop(self.graphs["bribery_ledger"],
                                 seed=1, state=state)
        self.assertEqual(played["finalNode"], "escalation")
        self.assertEqual(played["result"]["state"]["clocks"]["heat"], 1)
        self.assertNotIn("kel_the_unsigned",
                         played["scenes"][-1]["action"])

    def test_unknown_router_event_kind_raises(self):
        graph = self.graphs["bribery_ledger"]
        routed = {"events": [{"kind": "mystery"}], "path": []}
        with self.assertRaises(ValueError):
            scenes_from_route(graph, routed)

    def test_clock_change_without_check_raises(self):
        graph = self.graphs["bribery_ledger"]
        routed = {"events": [{"kind": "clock_change",
                              "clock": {"clock": "heat", "from": 0,
                                        "to": 1}}],
                  "path": []}
        with self.assertRaises(ValueError):
            scenes_from_route(graph, routed)

    def test_crisis_reset_delta_carries_climb_to_ten(self):
        graph = self.graphs["bribery_ledger"]
        routed = {"events": [
            {"kind": "story_route_check", "node": "locker_swap",
             "roll": {"roll": 4, "outcome": "failure"}},
            {"kind": "clock_change",
             "clock": {"clock": "heat", "from": 9, "to": 6,
                       "reset": True}}],
            "path": [{"node": "costly_win", "via": "terminal",
                      "text": "done"}]}
        specs = scenes_from_route(graph, routed, seed=1)
        delta = specs[0]["eventOverride"]["deltas"][0]
        self.assertEqual(delta["amount"], 1)
        self.assertEqual(delta["clock"], "heat")

    def test_scenes_are_deterministic_and_route_untouched(self):
        graph = self.graphs["the_unweighed_ash"]
        state = {"clocks": {"heat": 0, "toxicity": 0},
                 "discoveredIds": [], "standing": {}, "resources": {}}
        routed = route(graph["nodes"], graph["start"],
                       copy.deepcopy(state), seed=1)
        snapshot = copy.deepcopy(routed)
        first = scenes_from_route(graph, routed, seed=1)
        second = scenes_from_route(graph, routed, seed=1)
        self.assertEqual(first, second)
        self.assertEqual(routed, snapshot)
        played = run_router_loop(graph, seed=1)
        self.assertEqual(played["result"]["state"]["clocks"]["toxicity"],
                         1)


if __name__ == "__main__":
    unittest.main()
