"""Export schema version stamp tests, queue item 80.

Bundles and the report carry the stamp and generated counts, and
export_diff alarms on missing, mismatched, or stale stamps and on
count drift, instead of passing silently.
"""
import json
import tempfile
import unittest
from pathlib import Path

import frontmatter

from export_compiler import (
    SCHEMA_VERSION, build_report, compile_runtime, compile_voyage,
    count_objects)
from export_diff import check


def make_post(obj_id, obj_type, status, voyage):
    meta = {
        "id": obj_id, "type": obj_type, "name": obj_id, "status": status,
        "export": {"voyage": voyage, "bespoke": True},
        "hiddenFacts": [{"id": "fact.test", "text": "sealed"}],
    }
    return frontmatter.Post("Body text.", **meta)


def sample_objs():
    # Sorted by id, as main passes them, so ordering checks pass.
    return sorted([
        (Path("a.md"), make_post("quest.ready", "quest", "ready", True)),
        (Path("b.md"), make_post("quest.draft", "quest", "draft", True)),
        (Path("c.md"), make_post("item.bespoke", "item", "ready", False)),
    ], key=lambda pair: pair[1]["id"])


def write_exports(root, mutate=None):
    objs = sample_objs()
    runtime = compile_runtime(objs)
    voyage, barred = compile_voyage(objs)
    report = build_report(objs, runtime, voyage, barred)
    files = {"runtime_bundle.json": runtime,
             "voyage_export.json": voyage,
             "export_report.json": report}
    if mutate:
        mutate(files)
    for name, data in files.items():
        if data is not None:
            (root / name).write_text(json.dumps(data), encoding="utf-8")
    return files


class StampTests(unittest.TestCase):
    def test_bundles_and_report_carry_stamp_and_counts(self):
        objs = sample_objs()
        runtime = compile_runtime(objs)
        voyage, barred = compile_voyage(objs)
        report = build_report(objs, runtime, voyage, barred)
        for bundle in (runtime, voyage, report):
            self.assertEqual(bundle["schemaVersion"], SCHEMA_VERSION)
        self.assertEqual(runtime["version"], SCHEMA_VERSION)
        self.assertEqual(voyage["version"], SCHEMA_VERSION)
        self.assertEqual(runtime["counts"]["total"], 3)
        self.assertEqual(runtime["counts"]["byType"],
                         {"item": 1, "quest": 2})
        self.assertEqual(runtime["counts"]["byStatus"],
                         {"draft": 1, "ready": 2})
        self.assertEqual(voyage["counts"]["total"], 1)
        self.assertEqual(voyage["counts"]["byStatus"], {"ready": 1})
        generated = report["generatedCounts"]
        self.assertEqual(generated["corpus"], 3)
        self.assertEqual(generated["runtime"], runtime["counts"])
        self.assertEqual(generated["voyage"], voyage["counts"])
        self.assertEqual(generated["barredDraftOrBespoke"], 2)
        self.assertEqual(report["runtime"], 3)
        self.assertEqual(report["voyage"], 1)

    def test_count_objects_unknown_fallback(self):
        counts = count_objects([{"id": "x"}, {"id": "y", "type": "item",
                                               "metadata": {"status": "ready"}}])
        self.assertEqual(counts["byType"], {"item": 1, "unknown": 1})
        self.assertEqual(counts["byStatus"], {"ready": 1, "unknown": 1})


class DriftAlarmTests(unittest.TestCase):
    def run_check(self, mutate=None):
        with tempfile.TemporaryDirectory() as tmp:
            write_exports(Path(tmp), mutate)
            return check(tmp)

    def test_clean_exports_pass(self):
        result = self.run_check()
        self.assertTrue(result["ok"])
        self.assertEqual(result["schemaVersion"], SCHEMA_VERSION)
        self.assertEqual(result["schemaVersionDrift"], [])
        self.assertEqual(result["countDrift"], [])
        self.assertEqual(result["draftOrHiddenLeaks"], [])

    def test_missing_stamp_alarms(self):
        def mutate(files):
            del files["voyage_export.json"]["schemaVersion"]
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("voyage missing" in d
                            for d in result["schemaVersionDrift"]))

    def test_stale_stamp_alarms(self):
        def mutate(files):
            files["runtime_bundle.json"]["schemaVersion"] = SCHEMA_VERSION + 1
            files["runtime_bundle.json"]["version"] = SCHEMA_VERSION + 1
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("runtime schemaVersion" in d
                            for d in result["schemaVersionDrift"]))
        self.assertTrue(any("disagree" in d
                            for d in result["schemaVersionDrift"]))

    def test_legacy_version_mismatch_alarms(self):
        def mutate(files):
            files["voyage_export.json"]["version"] = SCHEMA_VERSION + 9
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("voyage version" in d
                            for d in result["schemaVersionDrift"]))

    def test_missing_report_alarms(self):
        def mutate(files):
            files["export_report.json"] = None
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("missing" in d
                            for d in result["schemaVersionDrift"]))

    def test_count_drift_alarms(self):
        def mutate(files):
            files["runtime_bundle.json"]["counts"]["total"] = 99
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("runtime generated counts" in d
                            for d in result["countDrift"]))

    def test_report_count_drift_alarms(self):
        def mutate(files):
            files["export_report.json"]["generatedCounts"]["voyage"]["total"] = 7
            files["export_report.json"]["voyage"] = 7
        result = self.run_check(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("generatedCounts.voyage" in d
                            for d in result["countDrift"]))
        self.assertTrue(any("report voyage count" in d
                            for d in result["countDrift"]))


if __name__ == "__main__":
    unittest.main()
