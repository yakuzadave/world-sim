"""Route graph validation. Reachability, tolls, pressure, isolation."""
import json
from collections import defaultdict, deque
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def graph():
    locations, routes = {}, []
    for p in CORPUS.rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("type") == "location":
            locations[post["id"]] = post.get("name")
        if post.get("type") == "route":
            routes.append(post)
    adjacency = defaultdict(list)
    for r in routes:
        adjacency[r["fromId"]].append(r["toId"])
        adjacency[r["toId"]].append(r["fromId"])
    isolated = [loc for loc in locations if loc not in adjacency]
    start = next(iter(adjacency), None)
    seen, queue = set(), deque([start]) if start else deque()
    while queue:
        node = queue.popleft()
        if node in seen:
            continue
        seen.add(node); queue.extend(adjacency[node])
    unreachable = [loc for loc in locations if loc not in seen]
    return {"locations": len(locations), "routes": len(routes),
            "isolated": isolated, "unreachableFromFirst": unreachable,
            "tolls": {r["id"]: r.get("toll") for r in routes},
            "pressureClocks": {r["id"]: r.get("pressureClock") for r in routes},
            "totalDistance": sum(r.get("distance", 0) for r in routes)}

if __name__ == "__main__":
    print(json.dumps(graph(), indent=2))
