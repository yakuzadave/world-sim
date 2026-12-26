"""Export diff, draft leak alarm, and schema version drift alarm.

Compares the runtime bundle, the Voyage export, and the export report
in one directory. Alarms, each as a plain string in the result:

- schemaVersionDrift: a stamp missing, stamps disagreeing between
  files, a stamp differing from the compiler SCHEMA_VERSION, or a
  legacy version field disagreeing with its schemaVersion stamp.
- countDrift: generated counts in a bundle or the report disagreeing
  with the objects actually present.
- draftOrHiddenLeaks: draft or hidden material in the Voyage export.

The command exits nonzero when any alarm fires or ordering breaks,
so batch_runner fails on drift instead of reporting it quietly.
"""
import json
import sys
from pathlib import Path

from export_compiler import SCHEMA_VERSION, count_objects

ROOT = Path(__file__).resolve().parent.parent


def _version_drift(named_bundles, report):
    drift = []
    stamps = {}
    for name, bundle in named_bundles:
        stamp = bundle.get("schemaVersion")
        stamps[name] = stamp
        if stamp is None:
            drift.append(f"{name} missing schemaVersion stamp")
        elif stamp != SCHEMA_VERSION:
            drift.append(
                f"{name} schemaVersion {stamp} != compiler {SCHEMA_VERSION}")
        legacy = bundle.get("version")
        if legacy is not None and stamp is not None and legacy != stamp:
            drift.append(f"{name} version {legacy} != schemaVersion {stamp}")
    if report is None:
        drift.append("export_report.json missing")
    else:
        stamp = report.get("schemaVersion")
        stamps["report"] = stamp
        if stamp is None:
            drift.append("report missing schemaVersion stamp")
        elif stamp != SCHEMA_VERSION:
            drift.append(
                f"report schemaVersion {stamp} != compiler {SCHEMA_VERSION}")
    present = {s for s in stamps.values() if s is not None}
    if len(present) > 1:
        drift.append(f"schemaVersion stamps disagree: {stamps}")
    return drift


def _count_drift(named_bundles, report, barred_count):
    drift = []
    for name, bundle in named_bundles:
        counts = bundle.get("counts")
        if counts is None:
            drift.append(f"{name} missing generated counts")
        elif counts != count_objects(bundle["objects"]):
            drift.append(f"{name} generated counts do not match objects")
    if report is not None:
        generated = report.get("generatedCounts")
        if generated is None:
            drift.append("report missing generatedCounts")
        else:
            by_name = dict(named_bundles)
            for key in ("runtime", "voyage"):
                if generated.get(key) != by_name[key].get("counts"):
                    drift.append(f"report generatedCounts.{key} drift")
            if generated.get("barredDraftOrBespoke") != barred_count:
                drift.append("report generatedCounts.barredDraftOrBespoke drift")
        for key, name in (("runtime", "runtime"), ("voyage", "voyage")):
            if report.get(key) != len(dict(named_bundles)[name]["objects"]):
                drift.append(f"report {key} count drift")
        if report.get("barredDraftOrBespoke") != barred_count:
            drift.append("report barredDraftOrBespoke count drift")
    return drift


def check(export_dir=None):
    export_dir = Path(export_dir or ROOT / "exports")
    voyage = json.loads((export_dir / "voyage_export.json").read_text())
    runtime = json.loads((export_dir / "runtime_bundle.json").read_text())
    report_path = export_dir / "export_report.json"
    report = (json.loads(report_path.read_text())
              if report_path.exists() else None)
    voyage_ids = [o["id"] for o in voyage["objects"]]
    runtime_ids = [o["id"] for o in runtime["objects"]]
    leaks = [o["id"] for o in voyage["objects"]
             if o.get("metadata", {}).get("status") == "draft"
             or "hiddenFacts" in o.get("metadata", {})
             or "hiddenInfo" in o.get("metadata", {})]
    barred = sorted(set(runtime_ids) - set(voyage_ids))
    named = [("runtime", runtime), ("voyage", voyage)]
    version_drift = _version_drift(named, report)
    count_drift = _count_drift(named, report, len(barred))
    voyage_sorted = voyage_ids == sorted(voyage_ids)
    runtime_sorted = runtime_ids == sorted(runtime_ids)
    ok = (not leaks and not version_drift and not count_drift
          and voyage_sorted and runtime_sorted)
    return {"schemaVersion": runtime.get("schemaVersion"),
            "expectedSchemaVersion": SCHEMA_VERSION,
            "schemaVersionDrift": version_drift,
            "countDrift": count_drift,
            "voyage": len(voyage_ids), "runtime": len(runtime_ids),
            "voyageSorted": voyage_sorted,
            "runtimeSorted": runtime_sorted,
            "draftOrHiddenLeaks": leaks,
            "barred": barred,
            "ok": ok}


if __name__ == "__main__":
    result = check()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["ok"] else 1)
