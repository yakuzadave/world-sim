"""Terminal effects canvas tests, queue item 102.

make_terminal_effects_canvas generates the canvas from the item
97 proposal data, 54 terminals with one node per proposed effect,
and refuses orphan nodes. The proposal label stays on the group
and on every quest header, so the canvas never reads as canon.
"""
import contextlib
import io
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import make_terminal_effects_canvas as maker
from canvas_report import report
from make_quest_branches_canvas import TERMINALS
from quest_branches import validate_all
from terminal_effects import PROPOSED, describe


class TerminalEffectsCanvasTests(unittest.TestCase):
    def setUp(self):
        self.graphs, errors = validate_all()
        self.assertEqual(errors, [])
        self.canvas = maker.build_canvas(self.graphs)
        self.effects = [effect for name in PROPOSED
                        for node in PROPOSED[name]
                        for effect in PROPOSED[name][node]]

    def test_counts_thirty_six_terminals(self):
        self.assertEqual(len(self.graphs), 18)
        terminals = sum(len(PROPOSED[name]) for name in PROPOSED)
        self.assertEqual(terminals, 54)
        # One group, one header and three terminals per graph,
        # one node per proposed effect.
        self.assertEqual(len(self.canvas.nodes),
                         1 + 18 * 4 + len(self.effects))
        # Header to terminal edges plus terminal to effect edges.
        self.assertEqual(len(self.canvas.edges),
                         54 + len(self.effects))

    def test_zero_orphans_and_report(self):
        self.assertEqual(maker.orphan_nodes(self.canvas), [])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "effects.canvas"
            out.write_text(self.canvas.to_json(), encoding="utf-8")
            text = report(out)
            self.assertIn("Validation: passed", text)
            self.assertIn("Orphan nodes: 0", text)
            self.assertIn("Round trip through PyJSONCanvas: ok", text)

    def test_proposal_labeled_on_group_and_headers(self):
        group = self.canvas.nodes[0]
        self.assertIn("proposal", group.label)
        self.assertIn("awaiting Dave approval", group.label)
        texts = [getattr(n, "text", "") or "" for n in self.canvas.nodes]
        joined = "\n".join(texts)
        self.assertEqual(
            joined.count("Effects land nowhere until Dave "
                         "approves item 97."), 18)
        self.assertEqual(joined.count("Graph status draft"), 4)
        self.assertEqual(joined.count("Graph status ready"), 14)

    def test_every_terminal_and_effect_on_canvas(self):
        texts = [getattr(n, "text", "") or "" for n in self.canvas.nodes]
        joined = "\n".join(texts)
        for graph in self.graphs.values():
            for terminal in TERMINALS:
                self.assertIn(graph["nodes"][terminal]["text"], joined)
        for effect in self.effects:
            self.assertIn(describe(effect) + ".", joined)

    def test_edge_labels_carry_terminal_and_kind(self):
        labels = Counter(e.label for e in self.canvas.edges)
        for terminal in TERMINALS:
            self.assertEqual(labels[terminal.replace("_", " ")], 18)
        for kind, count in Counter(e["kind"]
                                   for e in self.effects).items():
            self.assertEqual(labels[kind], count)
        self.assertEqual(set(labels) - {t.replace("_", " ")
                                        for t in TERMINALS},
                         {"clock", "standing", "debt", "fact"})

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
            self.assertEqual(len(data["nodes"]),
                             len(self.canvas.nodes))
            self.assertEqual(len(data["edges"]),
                             len(self.canvas.edges))


if __name__ == "__main__":
    unittest.main()
