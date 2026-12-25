import unittest
from quest_branches import load_graphs, validate_all
from story_router import route

class QuestBranchesTest(unittest.TestCase):
    def test_six_graphs_validate(self):
        graphs, errors = validate_all()
        self.assertEqual(len(graphs), 6)
        self.assertEqual(errors, [])

    def test_each_graph_routes_to_terminal(self):
        for name, graph in load_graphs().items():
            result = route(graph["nodes"], graph["start"], seed=7)
            self.assertIn(result["finalNode"], graph["nodes"], name)
            self.assertIn("text", graph["nodes"][result["finalNode"]], name)

    def test_conditional_escalation(self):
        graph = load_graphs()["privilege_bypass"]
        state = {"clocks": {"heat": 3, "toxicity": 0}, "discoveredIds": [],
                 "standing": {}, "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")

if __name__ == "__main__":
    unittest.main()
