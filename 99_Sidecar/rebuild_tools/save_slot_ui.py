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

import copy

import save_slots

valid_slot_name = save_slots.valid_slot_name


def chain_summary(active_quest):
    """Quest chain fields for a slot summary, queue item 118.

    No chain reads as plan and index null, length zero, remaining
    empty, so old slots and single quests keep one shape. A chain
    position is validated before it surfaces: a malformed plan
    raises instead of reaching the space payload.
    """
    empty = {"chainPlan": None, "chainIndex": None,
             "chainLength": 0, "chainRemaining": []}
    if not active_quest or active_quest.get("chainPlan") is None:
        if active_quest and active_quest.get("chainIndex") is not None:
            raise ValueError(
                "activeQuest chainIndex needs a chainPlan")
        return empty
    from quest_state import validate_position
    errors = validate_position(active_quest)
    if errors:
        raise ValueError("; ".join(errors))
    plan = copy.deepcopy(active_quest["chainPlan"])
    index = active_quest["chainIndex"]
    return {"chainPlan": plan, "chainIndex": index,
            "chainLength": len(plan),
            "chainRemaining": [entry["questId"]
                               for entry in plan[index + 1:]]}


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
        "activeQuest": data.get("activeQuest"),
        **chain_summary(data.get("activeQuest")),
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


def lifecycle_payload(action, *names, root=None):
    """Run one lifecycle action and return the refreshed UI payload.

    Actions are rename, copy, and delete. The payload is the same
    space_payload shape the build queue space consumes, so a caller
    can refresh the slot list in one step. No space write happens
    here, the caller decides whether to sync the payload.
    """
    if action == "rename" and len(names) == 2:
        save_slots.rename_slot(names[0], names[1], root=root)
    elif action == "copy" and len(names) == 2:
        save_slots.copy_slot(names[0], names[1], root=root)
    elif action == "delete" and len(names) == 1:
        save_slots.delete_slot(names[0], root=root)
    else:
        raise ValueError(f"unknown lifecycle action: {action!r}")
    payload = space_payload(root=root)
    payload["action"] = action
    payload["names"] = list(names)
    return payload


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    command = argv[0] if argv else "list"
    try:
        if command == "list" and len(argv) == 1:
            print(json.dumps(space_payload(), indent=2))
            return 0
        if command == "show" and len(argv) == 2:
            print(json.dumps(slot_summary(argv[1]), indent=2))
            return 0
        if command in ("rename", "copy") and len(argv) == 3:
            print(json.dumps(
                lifecycle_payload(command, argv[1], argv[2]), indent=2))
            return 0
        if command == "delete" and len(argv) == 2:
            print(json.dumps(
                lifecycle_payload(command, argv[1]), indent=2))
            return 0
    except (ValueError, FileNotFoundError, FileExistsError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    print("usage: save_slot_ui.py [list | show NAME | "
          "rename OLD NEW | copy OLD NEW | delete NAME]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
