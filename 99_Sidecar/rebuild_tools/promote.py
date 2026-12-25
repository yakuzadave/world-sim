"""Promote draft objects by ID. Provenance kept, export flags set."""
import argparse, json
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def promote(ids, date="2026-12-25", dry_run=False):
    wanted, done, missing = set(ids), [], set(ids)
    for p in CORPUS.rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id") in wanted:
            missing.discard(post["id"])
            if post.get("status") == "ready":
                done.append({"id": post["id"], "alreadyReady": True}); continue
            if not dry_run:
                post["status"] = "ready"; post["promoted"] = date
                export = post.get("export") or {}
                export["voyage"] = True; export["bespoke"] = True
                post["export"] = export
                p.write_text(frontmatter.dumps(post) + "\n")
            done.append({"id": post["id"], "promoted": not dry_run})
    return {"promoted": done, "missing": sorted(missing), "dryRun": dry_run}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--date", default="2026-12-25")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    print(json.dumps(promote(args.ids, args.date, args.dry_run), indent=2))

if __name__ == "__main__":
    main()
