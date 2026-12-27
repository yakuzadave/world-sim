"""Export diff, draft leak alarm, and schema version drift alarm.

Compares the runtime bundle, the Voyage export, and the export report
in one directory. Alarms, each as a plain string in the result:

- schemaVersionDrift: a stamp missing, stamps disagreeing between
  files, a stamp differing from the compiler SCHEMA_VERSION, or a
  legacy version field disagreeing with its schemaVersion stamp.
- countDrift: generated counts in a bundle or the report disagreeing
  with the objects actually present.
- draftOrHiddenLeaks: draft or hidden material in the Voyage export,
  draft quest branch graphs included.
- quest branch graph drift: a bundle missing its questBranches list,
  graph counts disagreeing with the graphs present, unsorted graph IDs,
  a Voyage graph absent from the runtime bundle, or report graph
  counts and barred graph names disagreeing with the bundles.

The command exits nonzero when any alarm fires or ordering breaks,
so batch_runner fails on drift instead of reporting it quietly.
"""
import json
import sys
from pathlib import Path

from export_compiler import SCHEMA_VERSION, count_graphs, count_objects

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
        elif {k: v for k, v in counts.items() if k != "questBranches"} \
                != count_objects(bundle["objects"]):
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


def _graph_drift(named_bundles, report):
    drift = []
    by_name = dict(named_bundles)
    graph_ids = {}
    for name, bundle in named_bundles:
        graphs = bundle.get("questBranches")
        if graphs is None:
            drift.append(f"{name} missing questBranches")
            graphs = []
        graph_ids[name] = [g.get("id") for g in graphs]
        if graph_ids[name] != sorted(graph_ids[name]):
            drift.append(f"{name} questBranches not sorted by id")
        counts = (bundle.get("counts") or {}).get("questBranches")
        if counts is None:
            drift.append(f"{name} missing questBranches counts")
        elif counts != count_graphs(graphs):
            drift.append(f"{name} questBranches counts do not match graphs")
    stray = sorted(set(graph_ids["voyage"]) - set(graph_ids["runtime"]))
    if stray:
        drift.append(f"voyage questBranches absent from runtime: {stray}")
    barred = sorted(set(graph_ids["runtime"]) - set(graph_ids["voyage"]))
    if by_name["voyage"].get("barredQuestBranches") != barred:
        drift.append("voyage barredQuestBranches drift")
    if report is not None:
        expected = {"runtime": len(graph_ids["runtime"]),
                    "voyage": len(graph_ids["voyage"]),
                    "barred": len(barred)}
        if report.get("questBranches") != expected:
            drift.append("report questBranches count drift")
        if report.get("barredQuestBranches") != barred:
            drift.append("report barredQuestBranches drift")
        generated = (report.get("generatedCounts") or {}).get("questBranches")
        expected_generated = {
            "runtime": (by_name["runtime"].get("counts") or {}).get(
                "questBranches"),
            "voyage": (by_name["voyage"].get("counts") or {}).get(
                "questBranches"),
            "barred": len(barred)}
        if generated != expected_generated:
            drift.append("report generatedCounts.questBranches drift")
    return drift, barred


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
    leaks += [g.get("id") for g in voyage.get("questBranches", [])
              if g.get("status") != "ready"]
    barred = sorted(set(runtime_ids) - set(voyage_ids))
    named = [("runtime", runtime), ("voyage", voyage)]
    version_drift = _version_drift(named, report)
    count_drift = _count_drift(named, report, len(barred))
    graph_drift, barred_graphs = _graph_drift(named, report)
    count_drift = count_drift + graph_drift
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
            "questBranches": {
                "runtime": len(runtime.get("questBranches", [])),
                "voyage": len(voyage.get("questBranches", [])),
                "barred": len(barred_graphs)},
            "barredQuestBranches": barred_graphs,
            "ok": ok}


if __name__ == "__main__":
    result = check()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["ok"] else 1)
