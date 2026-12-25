"""Rename object dry run alias reference list audit gate."""
import argparse, json
from corpus_loader import load_objects

def plan(old_id, new_name):
    objs = load_objects(); target = None; refs = []
    for path, post in objs:
        if post["id"] == old_id: target = post
        if old_id in str(dict(post.metadata)): refs.append(post["id"])
    return {"oldId":old_id,"oldName":target.get("name") if target else None,
            "newName":new_name,"formerNamePreserved":True,"references":refs,
            "apply":"orchestrator approval required"}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("old_id"); ap.add_argument("new_name")
    args = ap.parse_args(); print(json.dumps(plan(args.old_id, args.new_name), indent=2))

if __name__ == "__main__":
    main()
