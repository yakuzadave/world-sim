"""Index generator folder 07 style from corpus."""
import json
from collections import defaultdict
from corpus_loader import load_objects

def indexes():
    by_type = defaultdict(list); draft = []; hidden = []
    for _, post in load_objects():
        by_type[post.get("type")].append(post["id"])
        if post.get("status") == "draft": draft.append(post["id"])
        if post.get("hiddenFacts") or post.get("hiddenInfo"): hidden.append(post["id"])
    return {"types": {k: len(v) for k, v in sorted(by_type.items())},
            "draft": len(draft), "hidden": len(hidden)}

if __name__ == "__main__":
    print(json.dumps(indexes(), indent=2))
