"""Shared corpus loader for Vantarum tools."""
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def load_objects(include_templates=False):
    objs = []
    for p in sorted(CORPUS.rglob("*.md")):
        if not include_templates and "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs.append((p, post))
    return sorted(objs, key=lambda x: x[1]["id"])

def by_id(include_templates=False):
    return {post["id"]: post for _, post in load_objects(include_templates)}

def by_type(kind):
    return [post for _, post in load_objects() if post.get("type") == kind]
