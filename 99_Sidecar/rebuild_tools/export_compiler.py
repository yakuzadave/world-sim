"""Export compiler. Runtime bundle and Voyage shaped export.

Draft objects barred from Voyage export. Hidden facts stripped from
Voyage export, kept in runtime bundle for GM agents.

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

SCHEMA_VERSION = 1


def load():
    objs = []
    for p in sorted(CORPUS.rglob("*.md")):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs.append((p, post))
    return objs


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


def compile_runtime(objs):
    objects = [{"id": p["id"], "type": p.get("type"), "name": p.get("name"),
                "status": p.get("status"), "metadata": dict(p.metadata),
                "body": p.content} for _, p in objs]
    return {"format": "vantarum-runtime", "version": SCHEMA_VERSION,
            "schemaVersion": SCHEMA_VERSION,
            "counts": count_objects(objects),
            "objects": objects}


def compile_voyage(objs):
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
    bundle = {"format": "voyage-shaped", "version": SCHEMA_VERSION,
              "schemaVersion": SCHEMA_VERSION,
              "counts": count_objects(out),
              "objects": out}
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
        "generatedCounts": {
            "corpus": len(objs),
            "runtime": copy.deepcopy(runtime["counts"]),
            "voyage": copy.deepcopy(voyage["counts"]),
            "barredDraftOrBespoke": len(barred),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(ROOT / "exports"))
    args = ap.parse_args()
    objs = sorted(load(), key=lambda x: x[1]["id"])
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    runtime = compile_runtime(objs)
    voyage, barred = compile_voyage(objs)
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
