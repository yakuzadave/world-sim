"""Intake batch successor to build_corpus. Dry run rename check ledger draft."""
import argparse, json
from pathlib import Path
import frontmatter

RENAMES = {"Null Cartel":"The Unsigned","Echo Helix Spire":"Brownout Spire",
"Ledger Guild":"Guild of Stamped Mercy","Velvet Circuit":"The Black Switch"}

def scan(folder):
    rows = []
    for p in sorted(Path(folder).glob("*.md")):
        post = frontmatter.load(p)
        rows.append({"file":p.name,"id":post.get("id"),"type":post.get("type"),
                     "name":post.get("name"),"rename":RENAMES.get(post.get("name"))})
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); args = ap.parse_args()
    print(json.dumps(scan(args.folder), indent=2))

if __name__ == "__main__":
    main()
