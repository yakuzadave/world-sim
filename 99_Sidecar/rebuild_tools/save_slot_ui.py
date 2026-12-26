"""Save slot summaries for the build queue space UI.

The space shows campaign save slots without exposing hidden state.
Summaries carry clocks, counts, standing, and resources. Suspected
fact IDs stay a count only, matching the scene packet rule that
hidden facts surface as counts, never text or IDs. Discovered fact
IDs are already known to the player, so they are listed.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import save_slots

valid_slot_name = save_slots.valid_slot_name


def slot_summary(name, root=None):
    if not valid_slot_name(name):
        raise ValueError(f"invalid slot name: {name!r}")
    base = Path(root) if root is not None else save_slots.ROOT
    path = base / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(f"no save slot named {name}")
    state = save_slots.load_slot(name) if root is None else None
    if state is None:
        from campaign_persistence import load
        state = load(path)
    data = state.model_dump()
    events = data.get("eventLog") or []
    last_event = ""
    if events and isinstance(events[-1], dict):
        last_event = events[-1].get("id", "") or ""
    return {
        "name": name,
        "clocks": dict(sorted((data.get("clocks") or {}).items())),
        "discoveredFactIds": list(data.get("discoveredIds") or []),
        "discoveredCount": len(data.get("discoveredIds") or []),
        "suspectedCount": len(data.get("suspectedIds") or []),
        "standing": dict(sorted((data.get("standing") or {}).items())),
        "debtCount": len(data.get("debts") or []),
        "resources": dict(sorted((data.get("resources") or {}).items())),
        "triggerCooldowns": dict(
            sorted((data.get("triggerCooldowns") or {}).items())),
        "eventCount": len(events),
        "lastEventId": last_event,
        "modifiedAt": datetime.fromtimestamp(
            path.stat().st_mtime, tz=timezone.utc).isoformat(),
    }


def space_payload(root=None):
    base = Path(root) if root is not None else save_slots.ROOT
    names = (sorted(p.stem for p in base.glob("*.json"))
             if base.exists() else [])
    slots = []
    errors = []
    for name in names:
        try:
            slots.append(slot_summary(name, root=base))
        except Exception as exc:  # one bad slot must not blank the UI
            errors.append({"name": name, "error": str(exc)})
    return {"slots": slots, "slotCount": len(slots), "errors": errors}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    command = argv[0] if argv else "list"
    if command == "list":
        print(json.dumps(space_payload(), indent=2))
        return 0
    if command == "show" and len(argv) == 2:
        print(json.dumps(slot_summary(argv[1]), indent=2))
        return 0
    print("usage: save_slot_ui.py [list | show NAME]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
