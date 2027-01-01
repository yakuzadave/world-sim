"""Quest chain canvas tests, queue items 117 and 127.

make_quest_chain_canvas generates the canvas from the branch
graph files and the item 97 proposal data: chain plan steps,
terminal advance, save resume points, carry, and the proposal
preview track. The proposal label stays on the group, the
preview header, and the preview details, so the canvas never
reads as canon, and draft graphs stay labeled draft.
"""
import contextlib
import io
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import make_quest_chain_canvas as maker
from canvas_report import report
from make_quest_branches_canvas import TERMINALS
from quest_branches import validate_all
from terminal_effects import PROPOSED


class QuestChainCanvasTests(unittest.TestCase):
    def setUp(self):
        self.graphs, errors = validate_all()
        self.assertEqual(errors, [])
        self.canvas = maker.build_canvas(self.graphs)
        self.texts = [getattr(n, "text", "") or ""
                      for n in self.canvas.nodes]
        self.joined = "\n".join(self.texts)

    def test_counts_graphs_and_sections(self):
        self.assertEqual(len(self.graphs), 14)
        # One group, one hub, five section headers, then detail
        # nodes: two plan details and fourteen graph cards, three
        # terminal advance, four save resume, three carry, and
        # two proposal preview.
        self.assertEqual(len(self.canvas.nodes),
                         1 + 1 + 5 + 16 + 3 + 4 + 3 + 2)
        # Hub to header edges, header to detail edges, two
        # worked chain step edges, one save here edge.
        self.assertEqual(len(self.canvas.edges),
                         5 + 28 + 2 + 1)

    def test_zero_orphans_and_report(self):
        self.assertEqual(maker.orphan_nodes(self.canvas), [])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "chain.canvas"
            out.write_text(self.canvas.to_json(),
                           encoding="utf-8")
            text = report(out)
            self.assertIn("Validation: passed", text)
            self.assertIn("Orphan nodes: 0", text)
            self.assertIn("Round trip through PyJSONCanvas: ok",
                          text)

    def test_every_graph_card_on_canvas(self):
        for graph in self.graphs.values():
            self.assertIn(graph["id"], self.joined)
            self.assertIn(graph["questId"], self.joined)
        for terminal in TERMINALS:
            self.assertIn(terminal, self.joined)
        self.assertEqual(self.joined.count("Graph status ready"),
                         14)
        self.assertEqual(self.joined.count("Graph status draft"),
                         0)
        self.assertEqual(
            self.joined.count("Draft graph, bespoke only, "
                              "awaiting Dave promotion."), 0)
        labels = Counter(e.label for e in self.canvas.edges)
        self.assertEqual(labels["plan step"], 14)
        self.assertEqual(labels["step 1 of 2, remaining 1"], 1)
        self.assertEqual(labels["step 2 of 2, remaining 0"], 1)

    def test_chain_mechanics_on_canvas(self):
        for phrase in (
                "chainPlan", "chainIndex",
                "at least two quests",
                "startedNext", "chainComplete",
                "raises before any advance",
                "Save on the terminal text",
                "Save on the next start node",
                "Save mid graph in a later quest",
                "Resume never rerolls",
                "before values must equal the previous step "
                "after values",
                "no duplicates"):
            self.assertIn(phrase, self.joined)

    def test_proposal_labeled_and_lands_nowhere(self):
        group = self.canvas.nodes[0]
        self.assertIn("proposal preview labeled draft",
                      group.label)
        terminals = sum(len(PROPOSED[name]) for name in PROPOSED)
        self.assertEqual(terminals, 42)
        self.assertIn("42 terminals", self.joined)
        self.assertIn("Proposal, draft, bespoke only, origin "
                      "claude_draft.", self.joined)
        self.assertIn("Effects land nowhere until Dave "
                      "approves item 97.", self.joined)
        self.assertIn("Landed stays false.", self.joined)

    def test_labels_sync_with_save_slot_summary_shape(self):
        summary = maker.default_chain_summary(self.graphs)
        self.assertEqual(summary["chainLength"], 2)
        self.assertEqual(summary["chainIndex"], 0)
        self.assertEqual(summary["chainRemaining"],
                         ["quest.privilege_bypass"])
        label = maker.summary_label(summary)
        self.assertEqual(
            label,
            "chainLength 2, chainIndex 0, "
            "chainRemaining quest.privilege_bypass")
        # Group label, hub, worked detail, and save resume
        # header all carry the derived label, never a hand count.
        self.assertIn(label, self.canvas.nodes[0].label)
        self.assertGreaterEqual(self.joined.count(label), 3)
        self.assertIn("current quest is never counted as "
                      "remaining", self.joined)
        self.assertIn("No chain reads chainLength 0 with "
                      "chainRemaining empty", self.joined)
        self.assertIn(f"Worked chain summary: {label}.",
                      self.joined)

    def test_missing_default_graph_raises(self):
        graphs = dict(self.graphs)
        del graphs["bribery_ledger"]
        with self.assertRaises(ValueError):
            maker.build_canvas(graphs)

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
