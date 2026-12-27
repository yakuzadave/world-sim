"""Export compiler. Runtime bundle and Voyage shaped export.

Draft objects barred from Voyage export. Hidden facts stripped from
Voyage export, kept in runtime bundle for GM agents. Quest branch
graphs ride the same rule, queue item 89: the runtime bundle carries
every graph with its status, the Voyage export carries ready voyage
graphs only, draft graphs barred and named in the report.

Every bundle and the export report carry a schema version stamp and
generated counts, so a consumer can tell which export shape it holds
and export_diff can alarm on version or count drift between files.
Bump SCHEMA_VERSION whenever the bundle shape changes.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
BRANCH_DIR = CORPUS / "06_Campaigns" / "QuestBranches"

SCHEMA_VERSION = 2


def load():
    objs = []
    for p in sorted(CORPUS.rglob("*.md")):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs.append((p, post))
    return objs


def load_graphs(branch_dir=BRANCH_DIR):
    """Quest branch graphs sorted by id, empty when the folder is absent."""
    branch_dir = Path(branch_dir)
    if not branch_dir.is_dir():
        return []
    graphs = [json.loads(path.read_text())
              for path in sorted(branch_dir.glob("*.json"))]
    return sorted(graphs, key=lambda g: g.get("id") or "")


def count_graphs(graphs):
    """Generated counts for one bundle quest branch graph list."""
    by_status = Counter(g.get("status") or "unknown" for g in graphs)
    return {"total": len(graphs),
            "byStatus": dict(sorted(by_status.items()))}


def count_objects(objects):
    """Generated counts for one bundle object list, sorted by key."""
    by_type = Counter(o.get("type") or "unknown" for o in objects)
    by_status = Counter(
        o.get("status") or o.get("metadata", {}).get("status") or "unknown"
        for o in objects)
    return {
        "total": len(objects),
        "byType": dict(sorted(by_type.items())),
        "byStatus": dict(sorted(by_status.items())),
    }


def compile_runtime(objs, graphs=None):
    objects = [{"id": p["id"], "type": p.get("type"), "name": p.get("name"),
                "status": p.get("status"), "metadata": dict(p.metadata),
                "body": p.content} for _, p in objs]
    graphs = copy.deepcopy(graphs or [])
    counts = count_objects(objects)
    counts["questBranches"] = count_graphs(graphs)
    return {"format": "vantarum-runtime", "version": SCHEMA_VERSION,
            "schemaVersion": SCHEMA_VERSION,
            "counts": counts,
            "objects": objects,
            "questBranches": graphs}


def compile_voyage(objs, graphs=None):
    out, barred = [], []
    for _, p in objs:
        export = p.get("export") or {}
        if p.get("status") == "draft" or not export.get("voyage"):
            barred.append(p["id"])
            continue
        meta = {k: v for k, v in p.metadata.items()
                if k not in ("hiddenInfo", "hiddenFacts", "origin", "promoted")}
        out.append({"id": p["id"], "type": p.get("type"), "name": p.get("name"),
                    "metadata": meta, "body": p.content})
    voyage_graphs, barred_graphs = [], []
    for graph in graphs or []:
        export = graph.get("export") or {}
        if graph.get("status") != "ready" or not export.get("voyage"):
            barred_graphs.append(graph.get("id"))
            continue
        voyage_graphs.append({k: copy.deepcopy(v) for k, v in graph.items()
                              if k not in ("origin", "promoted")})
    counts = count_objects(out)
    counts["questBranches"] = count_graphs(voyage_graphs)
    bundle = {"format": "voyage-shaped", "version": SCHEMA_VERSION,
              "schemaVersion": SCHEMA_VERSION,
              "counts": counts,
              "objects": out,
              "questBranches": voyage_graphs,
              "barredQuestBranches": barred_graphs}
    return bundle, barred


def build_report(objs, runtime, voyage, barred):
    """Export report with the schema stamp and generated counts."""
    return {
        "schemaVersion": SCHEMA_VERSION,
        "corpus": len(objs),
        "runtime": len(runtime["objects"]),
        "voyage": len(voyage["objects"]),
        "barredDraftOrBespoke": len(barred),
        "barred": barred,
        "questBranches": {
            "runtime": len(runtime.get("questBranches", [])),
            "voyage": len(voyage.get("questBranches", [])),
            "barred": len(voyage.get("barredQuestBranches", [])),
        },
        "barredQuestBranches": list(voyage.get("barredQuestBranches", [])),
        "generatedCounts": {
            "corpus": len(objs),
            "runtime": copy.deepcopy(runtime["counts"]),
            "voyage": copy.deepcopy(voyage["counts"]),
            "barredDraftOrBespoke": len(barred),
            "questBranches": {
                "runtime": copy.deepcopy(
                    runtime["counts"].get("questBranches")),
                "voyage": copy.deepcopy(
                    voyage["counts"].get("questBranches")),
                "barred": len(voyage.get("barredQuestBranches", [])),
            },
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(ROOT / "exports"))
    args = ap.parse_args()
    objs = sorted(load(), key=lambda x: x[1]["id"])
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    graphs = load_graphs()
    runtime = compile_runtime(objs, graphs)
    voyage, barred = compile_voyage(objs, graphs)
    (out / "runtime_bundle.json").write_text(
        json.dumps(runtime, indent=2, default=str))
    (out / "voyage_export.json").write_text(
        json.dumps(voyage, indent=2, default=str))
    report = build_report(objs, runtime, voyage, barred)
    (out / "export_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: v for k, v in report.items() if k != "barred"},
                     indent=2))


if __name__ == "__main__":
    main()
