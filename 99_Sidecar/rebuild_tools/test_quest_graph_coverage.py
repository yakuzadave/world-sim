import copy
import unittest

from quest_graph_coverage import (EXCEPTIONS, audit,
                                  expected_export_counts, live_audit,
                                  render_report)

QUESTS = [
    {"id": "quest.alpha", "name": "Alpha", "status": "ready"},
    {"id": "quest.beta", "name": "Beta", "status": "draft"},
]
GRAPHS = [
    {"id": "quest_branch.alpha", "questId": "quest.alpha",
     "status": "ready", "export": {"voyage": True, "bespoke": True}},
]


class QuestGraphCoverageTest(unittest.TestCase):
    def test_live_coverage_clean(self):
        result = live_audit()
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["quests"], 19)
        self.assertEqual(result["graphs"], 18)
        self.assertEqual(result["covered"], 18)
        self.assertEqual(result["exceptions"], ["quest.the_verse_at_the_gate"])
        self.assertEqual(result["uncovered"], [])
        self.assertEqual(result["exportCounts"]["runtime"], 18)
        self.assertEqual(result["exportCounts"]["voyage"], 14)
        self.assertEqual(result["exportCounts"]["barred"], 4)
        self.assertEqual(len(result["exportCounts"]
                             ["barredQuestBranches"]), 4)

    def test_named_exception_covers_gap(self):
        result = audit(QUESTS, GRAPHS,
                       exceptions={"quest.beta": "graph queued"})
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["covered"], 1)
        self.assertEqual(result["exceptions"], ["quest.beta"])

    def test_missing_graph_without_exception_errors(self):
        result = audit(QUESTS, GRAPHS, exceptions={})
        self.assertEqual(result["uncovered"], ["quest.beta"])
        self.assertTrue(any("no named exception" in e
                            for e in result["errors"]))

    def test_stale_and_unknown_exceptions_error(self):
        result = audit(QUESTS, GRAPHS, exceptions={
            "quest.alpha": "already graphed",
            "quest.ghost": "no such quest",
            "quest.beta": "",
        })
        text = " ".join(result["errors"])
        self.assertIn("stale exception for quest.alpha", text)
        self.assertIn("exception names unknown quest quest.ghost", text)
        self.assertIn("exception for quest.beta needs a reason", text)

    def test_orphan_and_duplicate_graphs_error(self):
        graphs = GRAPHS + [
            dict(GRAPHS[0]),
            {"id": "quest_branch.ghost", "questId": "quest.ghost",
             "status": "draft",
             "export": {"voyage": False, "bespoke": True}},
        ]
        result = audit(QUESTS, graphs,
                       exceptions={"quest.beta": "graph queued"})
        text = " ".join(result["errors"])
        self.assertIn("duplicate branch graph for quest.alpha", text)
        self.assertIn("names unknown quest quest.ghost", text)

    def test_export_count_mismatch_errors(self):
        counts = expected_export_counts(GRAPHS)
        self.assertEqual(counts["runtime"], 1)
        self.assertEqual(counts["voyage"], 1)
        self.assertEqual(counts["barred"], 0)
        bad = copy.deepcopy(counts)
        bad["voyage"] = 0
        bad["barredQuestBranches"] = ["quest_branch.alpha"]
        result = audit(QUESTS, GRAPHS,
                       exceptions={"quest.beta": "graph queued"},
                       export_counts=bad)
        text = " ".join(result["errors"])
        self.assertIn("export questBranches voyage is 0", text)
        self.assertIn("barredQuestBranches does not match", text)

    def test_draft_graph_barred_from_voyage_counts(self):
        graphs = GRAPHS + [
            {"id": "quest_branch.beta", "questId": "quest.beta",
             "status": "draft",
             "export": {"voyage": False, "bespoke": True}},
        ]
        counts = expected_export_counts(graphs)
        self.assertEqual(counts["runtime"], 2)
        self.assertEqual(counts["voyage"], 1)
        self.assertEqual(counts["barredQuestBranches"],
                         ["quest_branch.beta"])

    def test_report_names_coverage_and_counts(self):
        result = live_audit()
        report = render_report(result)
        self.assertIn("status: ready", report)
        self.assertIn("quest.the_ninth_bell_count", report)
        self.assertEqual(list(EXCEPTIONS), ["quest.the_verse_at_the_gate"])
        self.assertIn("named exceptions 1", report)
        self.assertIn("runtime 18, voyage 14, barred 4", report)
        self.assertNotIn("\u2014", report)


if __name__ == "__main__":
    unittest.main()
