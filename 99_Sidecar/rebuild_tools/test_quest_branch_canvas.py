"""Quest branch canvas tests, queue item 98.

make_quest_branches_canvas generates the canvas from the twelve graph
JSON files, terminals and conditional edges included, and refuses
orphan nodes. The draft graph stays labeled draft on the canvas.
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import make_quest_branches_canvas as maker
from canvas_report import report
from quest_branches import validate_all


class QuestBranchCanvasTests(unittest.TestCase):
    def setUp(self):
        self.graphs, errors = validate_all()
        self.assertEqual(errors, [])
        self.canvas = maker.build_canvas(self.graphs)

    def test_counts_twelve_graphs(self):
        self.assertEqual(len(self.graphs), 18)
        # One group plus header, check, setback, three terminals each.
        self.assertEqual(len(self.canvas.nodes), 1 + 18 * 6)
        # Start, three outcomes, two conditional branches each.
        self.assertEqual(len(self.canvas.edges), 18 * 6)

    def test_zero_orphans_and_report(self):
        self.assertEqual(maker.orphan_nodes(self.canvas), [])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "branches.canvas"
            out.write_text(self.canvas.to_json(), encoding="utf-8")
            text = report(out)
            self.assertIn("Validation: passed", text)
            self.assertIn("Orphan nodes: 0", text)
            self.assertIn("Round trip through PyJSONCanvas: ok", text)

    def test_conditional_and_clock_edge_labels(self):
        labels = [e.label for e in self.canvas.edges]
        self.assertEqual(labels.count("else"), 18)
        self.assertTrue(any("fact." in label and "discovered" in label
                            for label in labels))
        self.assertTrue(any("standing at least 1" in label for label in labels))
        self.assertTrue(any(label.startswith("if heat at least 3")
                            for label in labels))
        self.assertTrue(any(label.startswith("if focus at least 2")
                            for label in labels))
        self.assertTrue(any("failure, heat plus 1" == label for label in labels))
        self.assertTrue(any("failure, toxicity plus 1" == label
                            for label in labels))

    def test_terminal_text_and_ready_status_on_canvas(self):
        texts = [getattr(n, "text", "") or "" for n in self.canvas.nodes]
        joined = "\n".join(texts)
        for graph in self.graphs.values():
            for terminal in maker.TERMINALS:
                self.assertIn(graph["nodes"][terminal]["text"], joined)
        self.assertEqual(joined.count("Status draft"), 4)
        self.assertEqual(joined.count("Status ready"), 14)

    def test_condition_label_kinds_and_unknown(self):
        self.assertEqual(maker.condition_label(None), "else")
        self.assertEqual(
            maker.condition_label({"kind": "clock_at_least",
                                   "clock": "heat", "value": 6}),
            "if heat at least 6")
        with self.assertRaises(ValueError):
            maker.condition_label({"kind": "moon_phase"})

    def test_deterministic_and_main_writes(self):
        again = maker.build_canvas(self.graphs)
        self.assertEqual(self.canvas.to_json(), again.to_json())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.canvas"
            original = maker.OUT
            maker.OUT = out
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    maker.main()
            finally:
                maker.OUT = original
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(len(data["nodes"]), 109)
            self.assertEqual(len(data["edges"]), 108)


if __name__ == "__main__":
    unittest.main()
