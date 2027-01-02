"""Tests for the terminal preview diversity sweep, item 126.

Proposal only: preview effects land nowhere, committed
terminals are branch clocks only, and the sweep mirrors the
item 114 dry run semantics through the same validator.
"""
import copy
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import terminal_preview_sweep as sweep_module
from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain import run_quest_chain


class TerminalPreviewSweepTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graphs = load_graphs()
        cls.result = sweep_module.sweep(
            range(1000), graphs=cls.graphs)

    def test_counts_sum_and_divergence_only_at_privilege(self):
        for scenario in self.result["scenarios"].values():
            for quest in scenario["perQuest"]:
                self.assertEqual(
                    sum(quest["committed"].values()), 1000)
                self.assertEqual(
                    sum(quest["preview"].values()), 1000)
            diverged = [q["diverged"]
                        for q in scenario["perQuest"]]
            self.assertEqual(diverged[0], 0)
            self.assertEqual(diverged[2], 0)
            self.assertEqual(
                scenario["metrics"]["divergedQuests"],
                sum(diverged))

    def test_heat_saturation_and_state_divergence(self):
        heat1 = self.result["scenarios"]["1"]
        heat2 = self.result["scenarios"]["2"]
        self.assertGreater(
            heat1["metrics"]["chainsWithDivergedTerminal"], 0)
        self.assertEqual(
            heat2["metrics"]["chainsWithDivergedTerminal"], 0)
        for scenario in self.result["scenarios"].values():
            self.assertEqual(
                scenario["metrics"]
                ["chainsWithDivergedFinalState"], 1000)
            self.assertGreater(
                scenario["finalHeat"]["previewMean"],
                scenario["finalHeat"]["committedMean"])
        self.assertIs(self.result["landed"], False)

    def test_invalid_relief_only_at_heat_zero(self):
        heat0 = self.result["scenarios"]["0"]
        invalid = {}
        for quest in heat0["perQuest"]:
            invalid.update(quest["invalid"])
        self.assertEqual(
            set(invalid), {"privilege_bypass.clean_win"})
        for heat in ("1", "2"):
            self.assertEqual(
                self.result["scenarios"][heat]["metrics"]
                ["invalidPreviewTerminals"], 0)

    def test_matches_quest_chain_preview_semantics(self):
        seed = 7
        outcome = sweep_module.run_chain(
            seed, self.graphs, heat=1)
        steps = [{"graph": self.graphs[name],
                  "seed": seed + index * 10000}
                 for index, name in enumerate(
                     sweep_module.CHAIN)]
        state = new_state()
        state["clocks"] = {"heat": 1, "toxicity": 0}
        chained = run_quest_chain(
            steps, state=copy.deepcopy(state),
            terminal_effects_proposal=True)
        proposal = chained["terminalEffectsProposal"]
        self.assertEqual(
            [row["committedTerminal"]
             for row in outcome["rows"]],
            [q["finalNode"] for q in chained["quests"]])
        self.assertEqual(
            [row["previewTerminal"] for row in outcome["rows"]],
            [q["previewFinalNode"] for q in proposal["quests"]])
        self.assertEqual(
            [row["previewValid"] for row in outcome["rows"]],
            [q["valid"] for q in proposal["quests"]])
        self.assertEqual(outcome["committed"]["clocks"],
                         chained["state"]["clocks"])
        self.assertEqual(
            outcome["preview"]["clocks"],
            proposal["previewFinal"]["clocks"])
        self.assertEqual(
            outcome["preview"]["factionStanding"],
            proposal["previewFinal"]["standing"])

    def test_unknown_and_unproposed_graphs_raise(self):
        with self.assertRaises(ValueError):
            sweep_module.sweep(
                range(2), graphs=self.graphs,
                chain=("no_such_quest", "bribery_ledger"))
        with self.assertRaises(ValueError):
            sweep_module.sweep(range(0), graphs=self.graphs)

    def test_report_labels_and_cli(self):
        text = sweep_module.render_markdown(self.result)
        for label in ("status: draft", "origin: claude_draft",
                      "bespoke: true", "voyage: false",
                      "Proposal only", "landed nowhere",
                      "awaiting Dave promotion",
                      "saturates"):
            self.assertIn(label, text)
        self.assertTrue(sweep_module.REPORT.exists())
        disk = sweep_module.REPORT.read_text()
        self.assertIn("2216 of 10000 chains", disk)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "sweep.md"
            argv = ["terminal_preview_sweep.py",
                    "--seeds", "10", "--out", str(out)]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(sweep_module.main(), 0)
            self.assertIn("Terminal Effects Preview", 
                          out.read_text())
            argv = ["terminal_preview_sweep.py",
                    "--seeds", "10", "--out", str(out),
                    "--check"]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(sweep_module.main(), 0)
            out.write_text("stale")
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(sweep_module.main(), 1)

    def test_full_chain_refresh_counts(self):
        chain = sweep_module.full_chain(self.graphs)
        self.assertEqual(chain, tuple(sorted(self.graphs)))
        self.assertGreaterEqual(len(chain), 17)
        result = sweep_module.sweep(
            range(200), graphs=self.graphs, chain=chain)
        self.assertEqual(result["chain"], list(chain))
        self.assertIs(result["landed"], False)
        for scenario in result["scenarios"].values():
            self.assertEqual(len(scenario["perQuest"]),
                             len(chain))
            for quest in scenario["perQuest"]:
                self.assertEqual(
                    sum(quest["committed"].values()), 200)
                self.assertEqual(
                    sum(quest["preview"].values()), 200)
            self.assertEqual(
                scenario["metrics"]
                ["chainsWithDivergedFinalState"], 200)
            self.assertIn("finalToxicity", scenario)
            self.assertGreater(
                scenario["finalHeat"]["previewMean"],
                scenario["finalHeat"]["committedMean"])
        diverged = [q["graph"] for q in
                    result["scenarios"]["1"]["perQuest"]
                    if q["diverged"]]
        self.assertIn("privilege_bypass", diverged)
        self.assertLess(len(diverged), len(chain))

    def test_refresh_report_labels_and_cli(self):
        chain = sweep_module.full_chain(self.graphs)
        result = sweep_module.sweep(
            range(50), graphs=self.graphs, chain=chain)
        text = sweep_module.render_refresh_markdown(result)
        for label in ("status: draft", "origin: claude_draft",
                      "bespoke: true", "voyage: false",
                      "Proposal only", "landed nowhere",
                      "Nothing was committed",
                      "awaiting Dave promotion",
                      "item 177"):
            self.assertIn(label, text)
        self.assertTrue(
            sweep_module.REFRESH_REPORT.exists())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "refresh.md"
            argv = ["terminal_preview_sweep.py", "--refresh",
                    "--seeds", "10", "--out", str(out)]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(sweep_module.main(), 0)
            self.assertIn("Chain Refresh", out.read_text())
            argv = argv + ["--check"]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(sweep_module.main(), 0)


if __name__ == "__main__":
    unittest.main()
