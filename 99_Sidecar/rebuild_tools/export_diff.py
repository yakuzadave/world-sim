"""Export diff and draft leak alarm."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def check(export_dir=None):
    export_dir = Path(export_dir or ROOT / "exports")
    voyage = json.loads((export_dir / "voyage_export.json").read_text())
    runtime = json.loads((export_dir / "runtime_bundle.json").read_text())
    voyage_ids = [o["id"] for o in voyage["objects"]]
    runtime_ids = [o["id"] for o in runtime["objects"]]
    leaks = [o["id"] for o in voyage["objects"]
             if o.get("metadata", {}).get("status") == "draft"
             or "hiddenFacts" in o.get("metadata", {})
             or "hiddenInfo" in o.get("metadata", {})]
    return {"voyage": len(voyage_ids), "runtime": len(runtime_ids),
            "voyageSorted": voyage_ids == sorted(voyage_ids),
            "runtimeSorted": runtime_ids == sorted(runtime_ids),
            "draftOrHiddenLeaks": leaks,
            "barred": sorted(set(runtime_ids) - set(voyage_ids))}

if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
