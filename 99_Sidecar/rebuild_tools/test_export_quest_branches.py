"""Quest branch graphs in export bundle tests, queue item 89.

Runtime bundle carries every graph with its status, Voyage bars draft
graphs, and export_diff drift alarm covers graph counts.
"""
import json
import tempfile
import unittest
from pathlib import Path

from export_compiler import (
    SCHEMA_VERSION, build_report, compile_runtime, compile_voyage,
    count_graphs, load_graphs)
from export_diff import check
from test_export_schema import sample_objs


def sample_graphs():
    return [
        {"id": "quest_branch.ready_one", "questId": "quest.ready_one",
         "status": "ready", "origin": "claude_draft",
         "promoted": "2026-12-27",
         "export": {"bespoke": True, "voyage": True},
         "start": "open", "nodes": {"open": {"text": "Done."}}},
        {"id": "quest_branch.draft_one", "questId": "quest.draft_one",
         "status": "draft", "origin": "claude_draft",
         "export": {"bespoke": True, "voyage": False},
         "start": "open", "nodes": {"open": {"text": "Draft."}}},
        {"id": "quest_branch.bespoke_one", "questId": "quest.bespoke_one",
         "status": "ready", "origin": "claude_draft",
         "promoted": "2026-12-27",
         "export": {"bespoke": True, "voyage": False},
         "start": "open", "nodes": {"open": {"text": "Bespoke."}}},
    ]


def write_exports(root, mutate=None):
    objs = sample_objs()
    graphs = sorted(sample_graphs(), key=lambda g: g["id"])
    runtime = compile_runtime(objs, graphs)
    voyage, barred = compile_voyage(objs, graphs)
    report = build_report(objs, runtime, voyage, barred)
    files = {"runtime_bundle.json": runtime,
             "voyage_export.json": voyage,
             "export_report.json": report}
    if mutate:
        mutate(files)
    for name, data in files.items():
        (root / name).write_text(json.dumps(data), encoding="utf-8")
    return files


class BundleGraphTests(unittest.TestCase):
    def test_runtime_carries_all_graphs_with_status(self):
        runtime = compile_runtime(sample_objs(), sample_graphs())
        self.assertEqual(runtime["schemaVersion"], SCHEMA_VERSION)
        self.assertEqual(len(runtime["questBranches"]), 3)
        self.assertEqual(runtime["counts"]["questBranches"],
                         {"total": 3,
                          "byStatus": {"draft": 1, "ready": 2}})
        draft = [g for g in runtime["questBranches"]
                 if g["status"] == "draft"]
        self.assertEqual(draft[0]["id"], "quest_branch.draft_one")

    def test_voyage_bars_draft_and_bespoke_graphs(self):
        voyage, _ = compile_voyage(sample_objs(), sample_graphs())
        self.assertEqual([g["id"] for g in voyage["questBranches"]],
                         ["quest_branch.ready_one"])
        self.assertEqual(voyage["barredQuestBranches"],
                         ["quest_branch.draft_one",
                          "quest_branch.bespoke_one"])
        self.assertEqual(voyage["counts"]["questBranches"],
                         {"total": 1, "byStatus": {"ready": 1}})

    def test_voyage_graph_strips_origin_and_promoted(self):
        voyage, _ = compile_voyage(sample_objs(), sample_graphs())
        graph = voyage["questBranches"][0]
        self.assertNotIn("origin", graph)
        self.assertNotIn("promoted", graph)
        self.assertEqual(graph["status"], "ready")

    def test_report_graph_counts(self):
        objs = sample_objs()
        graphs = sample_graphs()
        runtime = compile_runtime(objs, graphs)
        voyage, barred = compile_voyage(objs, graphs)
        report = build_report(objs, runtime, voyage, barred)
        self.assertEqual(report["questBranches"],
                         {"runtime": 3, "voyage": 1, "barred": 2})
        self.assertEqual(len(report["barredQuestBranches"]), 2)
        generated = report["generatedCounts"]["questBranches"]
        self.assertEqual(generated["runtime"]["total"], 3)
        self.assertEqual(generated["voyage"]["total"], 1)
        self.assertEqual(generated["barred"], 2)

    def test_no_graphs_still_stamps_empty_counts(self):
        runtime = compile_runtime(sample_objs())
        voyage, _ = compile_voyage(sample_objs())
        self.assertEqual(runtime["questBranches"], [])
        self.assertEqual(voyage["questBranches"], [])
        self.assertEqual(count_graphs([]), {"total": 0, "byStatus": {}})

    def test_real_graphs_draft_barred_from_voyage(self):
        graphs = load_graphs()
        self.assertEqual(len(graphs), 14)
        voyage, _ = compile_voyage([], graphs)
        self.assertEqual(len(voyage["questBranches"]), 6)
        self.assertEqual(voyage["barredQuestBranches"],
                         ["quest_branch.the_cold_safe_receipt",
                          "quest_branch.the_gate_book_names",
                          "quest_branch.the_hand_that_prayed_twice",
                          "quest_branch.the_mournlight_manifest",
                          "quest_branch.the_ninth_bell_count",
                          "quest_branch.the_short_ration_verse",
                          "quest_branch.the_unweighed_ash",
                          "quest_branch.the_wet_confession"])


class GraphDriftTests(unittest.TestCase):
    def run_check(self, mutate=None):
        with tempfile.TemporaryDirectory() as tmp:
            write_exports(Path(tmp), mutate)
            return check(tmp)

    def test_clean_graph_exports_pass(self):
        result = self.run_check()
        self.assertTrue(result["ok"])
        self.assertEqual(result["questBranches"],
                         {"runtime": 3, "voyage": 1, "barred": 2})
        self.assertEqual(result["draftOrHiddenLeaks"], [])

    def test_graph_count_tamper_alarms(self):
        def mutate(files):
            files["runtime_bundle.json"]["counts"]["questBranches"]["total"] = 9
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("questBranches counts" in d
                            for d in result["countDrift"]))

    def test_missing_quest_branches_alarms(self):
        def mutate(files):
            del files["voyage_export.json"]["questBranches"]
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("missing questBranches" in d
                            for d in result["countDrift"]))

    def test_draft_graph_leak_alarms(self):
        def mutate(files):
            draft = {"id": "quest_branch.draft_one", "status": "draft"}
            files["voyage_export.json"]["questBranches"].append(draft)
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertIn("quest_branch.draft_one",
                      result["draftOrHiddenLeaks"])

    def test_report_graph_drift_alarms(self):
        def mutate(files):
            files["export_report.json"]["questBranches"]["voyage"] = 5
            files["export_report.json"]["barredQuestBranches"] = []
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("report questBranches" in d
                            for d in result["countDrift"]))
        self.assertTrue(any("report barredQuestBranches" in d
                            for d in result["countDrift"]))


if __name__ == "__main__":
    unittest.main()
