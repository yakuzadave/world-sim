"""Export compiler sketch. Runtime bundle and Voyage shaped export.

Draft objects barred from Voyage export. Hidden facts stripped from
Voyage export, kept in runtime bundle for GM agents.
"""
import argparse, json
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def load():
    objs = []
    for p in sorted(CORPUS.rglob("*.md")):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs.append((p, post))
    return objs

def compile_runtime(objs):
    return {"format": "vantarum-runtime", "version": 1,
            "objects": [{"id": p["id"], "type": p.get("type"), "name": p.get("name"),
                         "status": p.get("status"), "metadata": dict(p.metadata),
                         "body": p.content} for _, p in objs]}

def compile_voyage(objs):
    out, barred = [], []
    for _, p in objs:
        export = p.get("export") or {}
        if p.get("status") == "draft" or not export.get("voyage"):
            barred.append(p["id"]); continue
        meta = {k: v for k, v in p.metadata.items()
                if k not in ("hiddenInfo", "hiddenFacts", "origin", "promoted")}
        out.append({"id": p["id"], "type": p.get("type"), "name": p.get("name"),
                    "metadata": meta, "body": p.content})
    return {"format": "voyage-shaped", "version": 1, "objects": out}, barred

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(ROOT / "exports"))
    args = ap.parse_args()
    objs = sorted(load(), key=lambda x: x[1]["id"])
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
    runtime = compile_runtime(objs)
    voyage, barred = compile_voyage(objs)
    (out / "runtime_bundle.json").write_text(json.dumps(runtime, indent=2, default=str))
    (out / "voyage_export.json").write_text(json.dumps(voyage, indent=2, default=str))
    report = {"corpus": len(objs), "runtime": len(runtime["objects"]),
              "voyage": len(voyage["objects"]), "barredDraftOrBespoke": len(barred),
              "barred": barred}
    (out / "export_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: v for k, v in report.items() if k != "barred"}, indent=2))

if __name__ == "__main__":
    main()
