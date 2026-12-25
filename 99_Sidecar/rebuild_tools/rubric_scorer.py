"""Rubric scorer mechanical gates corpus objects story items."""
import argparse, json, re
from corpus_loader import by_id, load_objects
from name_lint import lint as name_lint

def score_object(obj_id):
    objs = by_id(); post = objs.get(obj_id)
    if not post:
        return {"id": obj_id, "error": "not found"}
    criteria = {}
    criteria["schema"] = 3 if all(post.get(k) for k in ("id","type","name","status")) else 0
    banned = {b["id"] for b in name_lint()["bannedNames"]}
    criteria["naming"] = 0 if obj_id in banned else 3
    criteria["body"] = 2 if len(post.content.strip()) > 80 else 1
    criteria["exportFlags"] = 3 if isinstance(post.get("export"), dict) else 1
    criteria["provenance"] = 3 if post.get("origin") or post.get("status") == "ready" else 1
    average = sum(criteria.values()) / len(criteria)
    return {"id": obj_id, "type": post.get("type"), "status": post.get("status"),
            "criteria": criteria, "average": round(average, 2),
            "accept": average >= 2.0 and criteria["schema"] > 0 and criteria["naming"] > 0,
            "promotionReady": average >= 2.5}

def score_corpus():
    rows = [score_object(post["id"]) for _, post in load_objects()]
    return {"objects": len(rows), "accept": sum(r["accept"] for r in rows),
            "promotionReady": sum(r["promotionReady"] for r in rows),
            "belowAccept": [r["id"] for r in rows if not r["accept"]]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("id", nargs="?")
    args = ap.parse_args()
    print(json.dumps(score_object(args.id) if args.id else score_corpus(), indent=2))

if __name__ == "__main__":
    main()
