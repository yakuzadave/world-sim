"""Tests for save slot portable bundles, queue items 142 and 148."""
import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import save_slots
from quest_branches import load_graphs
from quest_chain_state import chain_status, load_chain_slot
from save_slot_portable import (BUNDLE_KIND, SCHEMA_VERSION, audit,
                                canonical, diff_paths, export_bundle,
                                import_bundle, import_file, main,
                                render_report, round_trip,
                                validate_bundle, write_export)

GRAPHS = load_graphs()
BY_ID = {g["id"]: g for g in GRAPHS.values()}
SECRET = "fact.secret_round_trip_probe"


class SaveSlotPortableTest(unittest.TestCase):
    def run_cli(self, argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(argv)
        return code, out.getvalue()

    def seed_slot(self, root, heat=2):
        save_slots.save_slot(
            "slot1",
            {"clocks": {"heat": heat, "toxicity": 0},
             "suspectedIds": [SECRET]},
            root=str(root))

    def test_audit_cases_all_equal_and_secret_count_only(self):
        result = audit()
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["caseCount"], 5)
        self.assertEqual(result["equalCount"], 5)
        by_slot = {c["sourceSlot"]: c for c in result["cases"]}
        self.assertEqual(by_slot["chain_mid"]["chainIndex"], 1)
        self.assertEqual(by_slot["chain_mid"]["chainRemaining"],
                         ["quest.managed_water"])
        self.assertEqual(by_slot["rich_last_step"]["chainIndex"], 2)
        self.assertNotIn(SECRET, json.dumps(result))
        self.assertNotIn(SECRET, render_report(result))

    def test_file_round_trip_resumes_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            target = Path(tmp) / "target"
            result = audit(root=source, include_synthetic=True)
            self.assertEqual(result["errors"], [])
            from save_slot_portable import _synthetic_cases
            _synthetic_cases(str(source))
            bundle_path = Path(tmp) / "chain_mid.bundle.json"
            bundle = write_export("chain_mid", bundle_path,
                                  root=str(source))
            self.assertEqual(bundle["kind"], BUNDLE_KIND)
            self.assertEqual(bundle["schemaVersion"], SCHEMA_VERSION)
            landed = import_file(bundle_path, root=str(target))
            self.assertEqual(landed, "chain_mid")
            state = load_chain_slot("chain_mid", BY_ID,
                                    root=str(target))
            status = chain_status(state, BY_ID)
            self.assertEqual(status["chainIndex"], 1)
            self.assertEqual(status["questId"],
                             "quest.privilege_bypass")
            self.assertEqual(
                canonical(save_slots.load_slot(
                    "chain_mid", root=str(source))),
                canonical(save_slots.load_slot(
                    "chain_mid", root=str(target))))

    def test_overwrite_refused_then_allowed_and_rename(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_slots.save_slot("slot1", {"clocks": {"heat": 2,
                                                      "toxicity": 0}},
                                 root=tmp)
            bundle = export_bundle("slot1", root=tmp)
            with self.assertRaises(FileExistsError):
                import_bundle(bundle, root=tmp)
            landed = import_bundle(bundle, name="slot1_copy",
                                   root=tmp)
            self.assertEqual(landed, "slot1_copy")
            bundle["state"]["clocks"]["heat"] = 4
            import_bundle(bundle, root=tmp, overwrite=True)
            self.assertEqual(
                save_slots.load_slot("slot1", root=tmp).clocks["heat"],
                4)

    def test_bad_bundles_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_slots.save_slot("slot1", {"clocks": {"heat": 2,
                                                      "toxicity": 0}},
                                 root=tmp)
            good = export_bundle("slot1", root=tmp)
            bad_bundles = []
            for mutate in (
                    lambda b: b.update(kind="other"),
                    lambda b: b.update(schemaVersion=99),
                    lambda b: b.update(slot="../escape"),
                    lambda b: b.update(state=None),
                    lambda b: b["state"].update(clocks={"heat": "hot"})):
                bad = copy.deepcopy(good)
                mutate(bad)
                bad_bundles.append(bad)
            for bad in bad_bundles:
                with self.assertRaises(ValueError):
                    validate_bundle(bad)
                with self.assertRaises(ValueError):
                    import_bundle(bad, name="landed", root=tmp)
            self.assertEqual(save_slots.list_slots(root=tmp),
                             ["slot1"])

    def test_malformed_chain_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            from save_slot_portable import _synthetic_cases
            _synthetic_cases(tmp)
            bundle = export_bundle("chain_mid", root=tmp)
            bundle["state"]["activeQuest"]["chainIndex"] = 9
            with self.assertRaises(ValueError):
                import_bundle(bundle, name="landed", root=tmp)
            self.assertNotIn("landed", save_slots.list_slots(root=tmp))
            bundle = export_bundle("chain_mid", root=tmp)
            bundle["state"]["activeQuest"]["chainPlan"][1]["seed"] = 5
            with self.assertRaises(ValueError):
                validate_bundle(bundle)

    def test_legacy_slot_normalizes_active_quest_null(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "legacy.json").write_text(json.dumps(
                {"clocks": {"heat": 2, "toxicity": 0}}))
            bundle = export_bundle("legacy", root=tmp)
            self.assertIsNone(bundle["state"]["activeQuest"])
            result = round_trip("legacy", root=tmp)
            self.assertTrue(result["equal"])
            self.assertEqual(result["diffs"], [])

    def test_diff_paths_names_nested_drift(self):
        before = {"clocks": {"heat": 2}, "eventLog": [{"kind": "a"}],
                  "standing": {"faction.x": 1}}
        after = {"clocks": {"heat": 3}, "eventLog": [{"kind": "b"}],
                 "standing": {}}
        self.assertEqual(diff_paths(before, after),
                         ["state.clocks.heat",
                          "state.eventLog[0].kind",
                          "state.standing.faction.x"])
        self.assertEqual(diff_paths(before, copy.deepcopy(before)),
                         [])

    def test_cli_report_export_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.md"
            with patch("sys.argv",
                       ["save_slot_portable.py", "--report",
                        str(report)]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(main(), 0)
            text = report.read_text()
            self.assertIn("status: draft", text)
            self.assertIn("origin: claude_draft", text)
            self.assertNotIn(SECRET, text)
            bundle_path = Path(tmp) / "slot1.bundle.json"
            with patch("sys.argv",
                       ["save_slot_portable.py", "--slot", "slot1",
                        "--export-to", str(bundle_path)]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(main(), 0)
            target = Path(tmp) / "target"
            with patch("sys.argv",
                       ["save_slot_portable.py", "--import-from",
                        str(bundle_path), "--root", str(target)]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(main(), 0)
            self.assertEqual(save_slots.list_slots(root=str(target)),
                             ["slot1"])

    def test_cli_subcommand_export_import_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            target = Path(tmp) / "target"
            self.seed_slot(source)
            bundle_path = Path(tmp) / "slot1.bundle.json"
            code, out = self.run_cli(
                ["export", "slot1", str(bundle_path),
                 "--root", str(source)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)["exported"], "slot1")
            self.assertNotIn(SECRET, out)
            self.assertIn(SECRET, bundle_path.read_text())
            code, out = self.run_cli(
                ["import", str(bundle_path), "--root", str(target)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)["imported"], "slot1")
            self.assertNotIn(SECRET, out)
            self.assertEqual(
                canonical(save_slots.load_slot("slot1", root=str(source))),
                canonical(save_slots.load_slot("slot1", root=str(target))))

    def test_cli_export_overwrite_refused_then_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            self.seed_slot(source)
            bundle_path = Path(tmp) / "slot1.bundle.json"
            bundle_path.write_text("KEEP")
            code, out = self.run_cli(
                ["export", "slot1", str(bundle_path),
                 "--root", str(source)])
            self.assertEqual(code, 1)
            self.assertIn("already exists", json.loads(out)["error"])
            self.assertEqual(bundle_path.read_text(), "KEEP")
            with self.assertRaises(FileExistsError):
                write_export("slot1", bundle_path, root=str(source))
            code, out = self.run_cli(
                ["export", "slot1", str(bundle_path),
                 "--root", str(source), "--overwrite"])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(bundle_path.read_text())["slot"],
                             "slot1")

    def test_cli_import_overwrite_refused_rename_then_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            self.seed_slot(source)
            bundle_path = Path(tmp) / "slot1.bundle.json"
            code, _out = self.run_cli(
                ["export", "slot1", str(bundle_path),
                 "--root", str(source)])
            self.assertEqual(code, 0)
            code, out = self.run_cli(
                ["import", str(bundle_path), "--root", str(source)])
            self.assertEqual(code, 1)
            self.assertIn("already exists", json.loads(out)["error"])
            code, out = self.run_cli(
                ["import", str(bundle_path), "--root", str(source),
                 "--name", "slot1_copy"])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)["imported"], "slot1_copy")
            code, out = self.run_cli(
                ["import", str(bundle_path), "--root", str(source),
                 "--overwrite"])
            self.assertEqual(code, 0)
            self.assertEqual(save_slots.list_slots(root=str(source)),
                             ["slot1", "slot1_copy"])

    def test_cli_validation_errors_surfaced_without_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "target"
            cases = {
                "bad_kind": {"kind": "other", "schemaVersion": 1,
                             "slot": "slot1", "state": {}},
                "bad_version": {"kind": BUNDLE_KIND, "schemaVersion": 99,
                                "slot": "slot1", "state": {}},
                "bad_state": {"kind": BUNDLE_KIND, "schemaVersion": 1,
                              "slot": "slot1",
                              "state": {"clocks": {"heat": "hot"},
                                        "suspectedIds": [SECRET]}},
            }
            for label, bundle in cases.items():
                path = Path(tmp) / f"{label}.json"
                path.write_text(json.dumps(bundle))
                code, out = self.run_cli(
                    ["import", str(path), "--root", str(target)])
                self.assertEqual(code, 1, label)
                self.assertIn("error", json.loads(out), label)
                self.assertNotIn(SECRET, out, label)
            broken = Path(tmp) / "broken.json"
            broken.write_text("{not json " + SECRET)
            code, out = self.run_cli(
                ["import", str(broken), "--root", str(target)])
            self.assertEqual(code, 1)
            self.assertIn("not valid JSON", json.loads(out)["error"])
            self.assertNotIn(SECRET, out)
            self.assertEqual(save_slots.list_slots(root=str(target)), [])

    def test_cli_usage_conflicts_are_errors_not_silent(self):
        conflict_sets = (
            ["--export-to", "a.json", "--import-from", "b.json",
             "--slot", "slot1"],
            ["--slot", "slot1"],
            ["--name", "landed"],
            ["--overwrite"],
            ["--export-to", "a.json"],
            ["--export-to", "a.json", "--slot", "slot1",
             "--report", "r.md"],
            ["--import-from", "b.json", "--slot", "slot1"],
            ["audit", "--overwrite"],
        )
        for argv in conflict_sets:
            code, out = self.run_cli(argv)
            self.assertEqual(code, 2, argv)
            self.assertIn("error", json.loads(out), argv)

    def test_cli_filesystem_failures_are_json_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            self.seed_slot(source)
            cases = (
                ["export", "missing", str(Path(tmp) / "o.json"),
                 "--root", str(source)],
                ["export", "slot1", tmp, "--root", str(source),
                 "--overwrite"],
                ["import", tmp, "--root", str(source)],
                ["import", str(Path(tmp) / "missing.json"),
                 "--root", str(source)],
            )
            for argv in cases:
                code, out = self.run_cli(argv)
                self.assertEqual(code, 1, argv)
                self.assertIn("error", json.loads(out), argv)
                self.assertNotIn(SECRET, out, argv)


if __name__ == "__main__":
    unittest.main()
