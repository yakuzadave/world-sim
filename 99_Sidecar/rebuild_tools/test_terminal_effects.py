"""Tests for the branch terminal effects proposal, item 97."""
import copy
import hashlib
import unittest
from pathlib import Path

import terminal_effects as te
from quest_branches import BRANCH_DIR, load_graphs


class TerminalEffectsTest(unittest.TestCase):
    def test_proposal_covers_every_terminal_cleanly(self):
        self.assertEqual(te.validate_proposal(), [])
        graphs = load_graphs()
        self.assertEqual(len(te.PROPOSED), 12)
        for name, graph in graphs.items():
            self.assertEqual(set(te.PROPOSED[name]),
                             te.terminals(graph))

    def test_dry_run_commits_every_terminal(self):
        rows = te.dry_run()
        self.assertEqual(len(rows), 36)
        self.assertTrue(all(r["valid"] for r in rows.values()))
        bribery = rows["bribery_ledger.escalation"]
        self.assertEqual(bribery["clocks"]["heat"], 4)
        self.assertEqual(bribery["debts"], 1)
        forged = rows["forged_debts.escalation"]
        self.assertEqual(forged["clocks"]["heat"], 1)

    def test_shape_errors_are_named(self):
        objects, facts = te.corpus_ids()
        bad = [
            {"kind": "clock", "clock": "heat", "amount": 3,
             "reason": "too much"},
            {"kind": "standing",
             "factionId": "faction.no_such_house", "amount": 1,
             "reason": "invented"},
            {"kind": "debt", "creditorId": "faction.the_unsigned",
             "amount": 0, "reason": "free"},
            {"kind": "fact", "factId": "fact.no_such_fact",
             "to": "known", "reason": "invented"},
            {"kind": "clock", "clock": "heat", "amount": 1,
             "reason": "duplicate pair"},
            {"kind": "omen", "reason": "unknown kind"},
        ]
        errors = te.validate_effects("x", "clean_win", bad,
                                     objects, facts)
        joined = " ".join(errors)
        for needle in ("more than 3", "clock amount",
                       "unknown faction", "debt amount",
                       "unknown fact", "fact to", "duplicate",
                       "unknown effect kind"):
            self.assertIn(needle, joined)

    def test_missing_reason_and_empty_list(self):
        objects, facts = te.corpus_ids()
        errors = te.validate_effects(
            "x", "clean_win",
            [{"kind": "clock", "clock": "heat", "amount": 1}],
            objects, facts)
        self.assertTrue(any("needs a reason" in e
                            for e in errors))
        self.assertTrue(te.validate_effects(
            "x", "clean_win", [], objects, facts))

    def test_coverage_errors_for_missing_and_extra(self):
        proposed = copy.deepcopy(te.PROPOSED)
        del proposed["bribery_ledger"]["clean_win"]
        proposed["bribery_ledger"]["locker_swap"] = [
            {"kind": "clock", "clock": "heat", "amount": 1,
             "reason": "check node"}]
        errors = te.validate_proposal(proposed)
        joined = " ".join(errors)
        self.assertIn("no proposed effects", joined)
        self.assertIn("non terminal", joined)

    def test_graph_files_untouched_by_proposal(self):
        before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in Path(BRANCH_DIR).glob("*.json")}
        te.validate_proposal()
        te.dry_run()
        te.render_markdown()
        after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in Path(BRANCH_DIR).glob("*.json")}
        self.assertEqual(before, after)
        for graph in load_graphs().values():
            for node in graph["nodes"].values():
                self.assertNotIn("effects", node)

    def test_render_is_labeled_proposal(self):
        text = te.render_markdown()
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("No corpus change", text)
        self.assertIn("36 terminals across 12 graphs", text)
        self.assertNotIn("\u2014", text)


if __name__ == "__main__":
    unittest.main()
