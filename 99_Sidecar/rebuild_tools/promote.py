"""Promote draft objects and quest branch graphs by ID.

Markdown corpus objects promote by their frontmatter id. Quest branch
graphs promote by their quest_branch id, distinct from the parent quest
id, so a graph and its ready quest never collide. Provenance origin
claude_draft is kept, a promoted date is stamped, and export voyage and
bespoke are both set true. Ready graphs are thereby named for export
bundle inclusion, which queue item 89 implements in the compiler.
Nothing promotes without an explicit ID list, and dry run writes
nothing.
"""
import argparse, json
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def _promote_graphs(wanted, missing, done, date, dry_run):
    branch_dir = CORPUS / "06_Campaigns" / "QuestBranches"
    if not branch_dir.is_dir():
        return
    for p in sorted(branch_dir.glob("*.json")):
        graph = json.loads(p.read_text())
        if graph.get("id") not in wanted:
            continue
        missing.discard(graph["id"])
        if graph.get("status") == "ready":
            done.append({"id": graph["id"], "kind": "quest_branch",
                         "alreadyReady": True})
            continue
        if not dry_run:
            graph["status"] = "ready"
            graph["promoted"] = date
            export = graph.get("export") or {}
            export["voyage"] = True
            export["bespoke"] = True
            graph["export"] = export
            p.write_text(json.dumps(graph, indent=2) + "\n")
        done.append({"id": graph["id"], "kind": "quest_branch",
                     "promoted": not dry_run})

def promote(ids, date="2026-12-25", dry_run=False):
    wanted, done, missing = set(ids), [], set(ids)
    for p in CORPUS.rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id") in wanted:
            missing.discard(post["id"])
            if post.get("status") == "ready":
                done.append({"id": post["id"], "kind": "object",
                             "alreadyReady": True}); continue
            if not dry_run:
                post["status"] = "ready"; post["promoted"] = date
                export = post.get("export") or {}
                export["voyage"] = True; export["bespoke"] = True
                post["export"] = export
                p.write_text(frontmatter.dumps(post) + "\n")
            done.append({"id": post["id"], "kind": "object",
                         "promoted": not dry_run})
    _promote_graphs(wanted, missing, done, date, dry_run)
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
