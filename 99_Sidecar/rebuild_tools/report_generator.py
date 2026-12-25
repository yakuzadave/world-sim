"""Report generator. Numbers first summary from corpus and queue."""
import json
from collections import Counter
from corpus_loader import load_objects
from queue_manager import summary as queue_summary
from schema_lint import lint
from route_graph import graph

def report():
    objs = load_objects()
    types = Counter(p.get("type") for _, p in objs)
    status = Counter(p.get("status") for _, p in objs)
    schema = lint(); routes = graph()
    return {"corpus": len(objs), "types": dict(types), "status": dict(status),
            "schemaErrors": schema["errors"], "emptyFields": schema["emptyFields"],
            "isolatedLocations": routes["isolated"], "queue": queue_summary()}

if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
