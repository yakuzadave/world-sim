"""Vantarum parser frontmatter body tables links hidden facts contracts rubric."""
import argparse, json, re
from pathlib import Path
import frontmatter
from contract_validator import TYPE_FIELDS, UNIVERSAL
from name_lint import BAN

LINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
TABLE_ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|", re.M)
HIDDEN = re.compile(r"\[!hidden\]|hiddenInfo|hiddenFacts", re.I)

def parse_file(path):
    if "08_Templates" in str(path):
        text = Path(path).read_text()
        return {"path":str(path),"type":"template","templater":text.count("<%"),
                "contractMissing":[],"bannedNameWords":[],"rubricGate":True,
                "tableRows":[],"links":[],"hiddenMarkers":0,"bodyWords":len(text.split())}
    try:
        post = frontmatter.load(path)
    except Exception as exc:
        return {'path':str(path),'error':str(exc),'rubricGate':False,'contractMissing':['yaml']}
    body = post.content
    missing = [f for f in UNIVERSAL + TYPE_FIELDS.get(post.get("type"), [])
               if post.get(f) in (None, "", [])]
    banned = [b for b in BAN if re.search(rf"\b{b}\b", str(post.get("name","")).lower())]
    return {"path": str(path), "id": post.get("id"), "type": post.get("type"),
            "name": post.get("name"), "status": post.get("status"),
            "links": LINK.findall(body),
            "tableRows": [{"roll": int(r), "outcome": o} for r, o in TABLE_ROW.findall(body)],
            "hiddenMarkers": len(HIDDEN.findall(body + str(dict(post.metadata)))),
            "contractMissing": missing, "bannedNameWords": banned,
            "rubricGate": not missing and not banned,
            "bodyWords": len(body.split())}

def parse_folder(folder):
    rows = [parse_file(p) for p in sorted(Path(folder).rglob("*.md"))]
    return {"files": len(rows), "rubricGatePass": sum(r["rubricGate"] for r in rows),
            "contractMissing": sum(len(r["contractMissing"]) for r in rows), "rows": rows}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path"); args = ap.parse_args()
    p = Path(args.path)
    print(json.dumps(parse_folder(p) if p.is_dir() else parse_file(p), indent=2))

if __name__ == "__main__":
    main()
