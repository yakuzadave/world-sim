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
        self.assertEqual(len(te.PROPOSED), 18)
        for name, graph in graphs.items():
            self.assertEqual(set(te.PROPOSED[name]),
                             te.terminals(graph))

    def test_dry_run_commits_every_terminal(self):
        rows = te.dry_run()
        self.assertEqual(len(rows), 54)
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

    def test_census_recounts_every_graph_on_disk(self):
        data = te.census()
        self.assertEqual(data["graphs"], 18)
        self.assertEqual(data["graphsByStatus"],
                         {"draft": 4, "ready": 14})
        self.assertEqual(data["draftGraphs"],
                         ["the_sealed_writ_box",
                          "the_second_soft_glove",
                          "the_settling_seals",
                          "the_stamped_tag_row"])
        self.assertEqual(data["terminals"], 54)
        self.assertEqual(data["effects"], 125)
        self.assertEqual(data["byKind"],
                         {"clock": 23, "debt": 27,
                          "fact": 37, "standing": 38})
        self.assertEqual(data["effectsPerTerminal"],
                         {"2": 37, "3": 17})
        self.assertEqual(data["validationErrors"], [])
        self.assertEqual(data["dryRunValid"], 54)
        self.assertEqual(data["dryRunTotal"], 54)

    def test_census_shape_and_relief(self):
        data = te.census()
        self.assertEqual(data["byNodeKind"]["clean_win.standing"],
                         17)
        self.assertEqual(data["byNodeKind"]["escalation.clock"],
                         16)
        self.assertEqual(data["reliefTerminals"],
                         ["forged_debts.escalation",
                          "privilege_bypass.clean_win"])
        self.assertEqual(data["factTo"],
                         {"discovered": 19, "suspected": 18})
        self.assertEqual(data["standingNet"], 4)
        self.assertEqual(data["debtTotal"], 30)

    def test_census_render_is_labeled_draft(self):
        text = te.render_census_markdown()
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("proposal stays unapproved", text)
        self.assertIn("Terminals 54, proposed effects 125", text)
        self.assertNotIn("\u2014", text)
        self.assertNotIn("eleven", te.render_markdown())

    def test_render_is_labeled_proposal(self):
        text = te.render_markdown()
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("No corpus change", text)
        self.assertIn("54 terminals across 18 graphs", text)
        self.assertNotIn("\u2014", text)


if __name__ == "__main__":
    unittest.main()
