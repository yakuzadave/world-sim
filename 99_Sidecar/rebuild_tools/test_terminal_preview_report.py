"""Tests for the terminal effects preview report, item 120.

Proposal only: the report shows what approving item 97 would
change on one named chain. Effects land nowhere and the
committed chain is asserted identical with the flag on or off
inside run_preview itself.
"""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import terminal_preview_report as report


class TerminalPreviewReportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = report.run_preview()
        cls.text = report.render_markdown(cls.result)

    def test_named_chain_diverges_at_privilege_bypass(self):
        rows = self.result["rows"]
        self.assertEqual(
            [row["graph"] for row in rows],
            ["bribery_ledger", "privilege_bypass",
             "forged_debts"])
        self.assertEqual(self.result["divergedTerminals"], 1)
        self.assertEqual(rows[1]["committedTerminal"],
                         "costly_win")
        self.assertEqual(rows[1]["previewTerminal"],
                         "escalation")
        self.assertTrue(rows[1]["diverged"])
        self.assertFalse(rows[0]["diverged"])
        self.assertFalse(rows[2]["diverged"])

    def test_preview_state_compounds_past_committed(self):
        self.assertEqual(
            self.result["committedFinal"]["clocks"],
            {"heat": 3, "toxicity": 0})
        self.assertEqual(
            self.result["previewFinal"]["clocks"],
            {"heat": 7, "toxicity": 0})
        self.assertEqual(
            self.result["committedFinal"]["standing"], {})
        self.assertEqual(
            self.result["previewFinal"]["standing"],
            {"faction.guild_of_stamped_mercy": -1,
             "faction.municipal_enclosure": -1})
        self.assertEqual(
            self.result["previewFinal"]["discoveredFactIds"],
            ["fact.municipal_enclosure"])
        self.assertEqual(
            self.result["previewFinal"]["suspectedFactIds"],
            ["fact.kel_the_unsigned"])

    def test_proposal_labels_and_landed_false(self):
        self.assertIs(self.result["landed"], False)
        self.assertIs(self.result["previewValid"], True)
        for label in ("status: ready", "promoted: 2026-12-31",
                      "origin: claude_draft",
                      "bespoke: true", "voyage: true",
                      "Proposal only", "landed nowhere",
                      "Promoted by Dave"):
            self.assertIn(label, self.text)
        self.assertNotIn("0 discovered", self.text)

    def test_report_on_disk_matches_fresh_render(self):
        self.assertEqual(report.REPORT.read_text(), self.text)

    def test_unknown_graph_raises(self):
        with self.assertRaises(ValueError):
            report.run_preview(
                chain=(("no_such_quest", 0),
                       ("bribery_ledger", 0)))

    def test_cli_write_and_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "preview.md"
            argv = ["terminal_preview_report.py",
                    "--out", str(out)]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(report.main(), 0)
            self.assertEqual(out.read_text(), self.text)
            argv = ["terminal_preview_report.py",
                    "--out", str(out), "--check"]
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(report.main(), 0)
            out.write_text("stale")
            with patch("sys.argv", argv):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(report.main(), 1)


if __name__ == "__main__":
    unittest.main()
