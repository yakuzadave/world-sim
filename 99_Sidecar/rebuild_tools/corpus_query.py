"""Query Vantarum corpus and build scene packets. Stdlib plus python-frontmatter."""
import argparse, json
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def load():
    objects = {}
    for p in CORPUS.rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objects[post["id"]] = (p, post)
    return objects

def cmd_list(args):
    objs = load()
    rows = [(i, p.get("type"), p.get("name"), p.get("status")) for i, (_, p) in objs.items()
            if not args.type or p.get("type") == args.type]
    for row in sorted(rows):
        print("\t".join(str(x) for x in row))
    print(f"{len(rows)} objects")

def cmd_show(args):
    objs = load()
    if args.id not in objs:
        raise SystemExit(f"unknown id {args.id}")
    path, post = objs[args.id]
    print(json.dumps(dict(post.metadata), indent=2, default=str))
    print(post.content)

def cmd_scene(args):
    objs = load()
    if args.location_id not in objs:
        raise SystemExit(f"unknown location {args.location_id}")
    _, loc = objs[args.location_id]
    factions = [objs[f][1].get("name") for f in loc.get("factionIds") or [] if f in objs]
    npcs = [p.get("name") for _, p in objs.values() if p.get("locationId") == args.location_id]
    packet = {
        "locationId": args.location_id,
        "location": loc.get("name"),
        "visualTags": loc.get("visualTags") or [],
        "factions": factions,
        "npcsPresent": npcs,
        "visibleFacts": [loc.get("basicInfo")],
        "hiddenFactCount": 1 if loc.get("hiddenInfo") else 0,
        "clocks": {"heat": args.heat, "toxicity": args.toxicity},
    }
    print(json.dumps(packet, indent=2))

def cmd_search(args):
    objs = load()
    q = args.query.lower()
    hits = [(i, p.get("name")) for i, (_, p) in objs.items()
            if q in str(p.get("name", "")).lower() or q in p.content.lower()]
    for i, name in sorted(hits):
        print(f"{i}\t{name}")
    print(f"{len(hits)} hits")

def main():
    ap = argparse.ArgumentParser(description="Vantarum corpus query")
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("list"); p.add_argument("--type"); p.set_defaults(fn=cmd_list)
    p = sub.add_parser("show"); p.add_argument("id"); p.set_defaults(fn=cmd_show)
    p = sub.add_parser("scene"); p.add_argument("location_id")
    p.add_argument("--heat", type=int, default=0); p.add_argument("--toxicity", type=int, default=0)
    p.set_defaults(fn=cmd_scene)
    p = sub.add_parser("search"); p.add_argument("query"); p.set_defaults(fn=cmd_search)
    args = ap.parse_args(); args.fn(args)

if __name__ == "__main__":
    main()
