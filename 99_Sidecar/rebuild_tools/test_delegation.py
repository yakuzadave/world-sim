import unittest
from corpus_loader import load_objects, by_type
from queue_manager import summary
from report_generator import report
from schema_lint import lint
from route_graph import graph

class DelegationTests(unittest.TestCase):
    def test_loader(self):
        self.assertGreater(len(load_objects()), 100)
        self.assertEqual(len(by_type("quest")), 15)
    def test_queue(self):
        s = summary(); self.assertGreater(s["total"], 30); self.assertIn("next", s)
    def test_report(self):
        r = report(); self.assertEqual(r["schemaErrors"], []); self.assertEqual(r["isolatedLocations"], [])
    def test_lint_graph(self):
        self.assertEqual(lint()["errors"], []); self.assertEqual(graph()["isolated"], [])

if __name__ == "__main__":
    unittest.main()
