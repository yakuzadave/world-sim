"""Save slot lifecycle writes for the build queue space.

Local save files stay the source of truth. A lifecycle action runs
against the files first, through save_slot_ui.lifecycle_payload, and
the refreshed summaries are what gets written to the space with its
set_save_slots action. This module validates that payload before the
write and verifies the space read back after it.

Suspected facts surface as a count only. Any payload or read back
carrying suspected or hidden fact IDs is rejected, never synced.
Slot names pass the same guard as save_slots: letters, digits,
underscore, and hyphen, starting with a letter or digit.
"""
import copy
import json
import sys

import save_slots
from save_slot_ui import lifecycle_payload, space_payload

FORBIDDEN_KEYS = {"suspectedIds", "suspected_ids", "hiddenFacts",
                  "hiddenIds", "hidden_ids"}
ACTIONS = ("rename", "copy", "delete")


def _forbidden_paths(value, path="$"):
    found = []
    if isinstance(value, dict):
        for key, item in value.items():
            if key in FORBIDDEN_KEYS:
                found.append(f"{path}.{key}")
            found.extend(_forbidden_paths(item, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            found.extend(_forbidden_paths(item, f"{path}[{index}]"))
    return found


def _validate_chain(slot):
    """Chain fields on one summary must agree with each other.

    The top level chainPlan and chainIndex mirror the activeQuest
    position. Drift between the two, a plan under two steps, an
    index out of range, or a remaining list that does not match
    the plan tail all reject the payload before any space write.
    """
    name = slot.get("name")
    plan = slot.get("chainPlan")
    index = slot.get("chainIndex")
    active = slot.get("activeQuest") or {}
    if plan is None:
        if index is not None or slot.get("chainLength", 0) != 0 \
                or slot.get("chainRemaining"):
            raise ValueError(
                f"slot {name} chain fields without a chainPlan")
        if active.get("chainPlan") is not None:
            raise ValueError(
                f"slot {name} chainPlan missing from summary")
        return
    if not isinstance(plan, list) or len(plan) < 2:
        raise ValueError(
            f"slot {name} chainPlan needs two or more steps")
    for entry in plan:
        if not isinstance(entry, dict) \
                or not str(entry.get("questId", "")).startswith(
                    "quest.") \
                or entry.get("graphId") != "quest_branch." + str(
                    entry.get("questId", ""))[len("quest."):] \
                or not isinstance(entry.get("seed"), int) \
                or isinstance(entry.get("seed"), bool):
            raise ValueError(
                f"slot {name} chainPlan step malformed")
    if not isinstance(index, int) or isinstance(index, bool) \
            or not 0 <= index < len(plan):
        raise ValueError(f"slot {name} chainIndex out of range")
    if slot.get("chainLength") != len(plan):
        raise ValueError(f"slot {name} chainLength mismatch")
    remaining = [entry["questId"] for entry in plan[index + 1:]]
    if slot.get("chainRemaining") != remaining:
        raise ValueError(f"slot {name} chainRemaining mismatch")
    if active.get("chainPlan") != plan \
            or active.get("chainIndex") != index:
        raise ValueError(
            f"slot {name} chain fields drift from activeQuest")
    current = plan[index]
    if active.get("questId") != current["questId"] \
            or active.get("graphId") != current["graphId"]:
        raise ValueError(
            f"slot {name} chainPlan current step mismatch")


def validate_space_payload(payload):
    """Return the set_save_slots argument shape, or raise ValueError."""
    if not isinstance(payload, dict):
        raise ValueError("space payload must be an object")
    forbidden = _forbidden_paths(payload)
    if forbidden:
        raise ValueError(
            "suspected facts stay a count only, forbidden keys: "
            + ", ".join(forbidden))
    slots = payload.get("slots")
    if not isinstance(slots, list):
        raise ValueError("space payload slots must be a list")
    errors = payload.get("errors") or []
    if not isinstance(errors, list):
        raise ValueError("space payload errors must be a list")
    names = []
    for slot in slots:
        if not isinstance(slot, dict):
            raise ValueError("each slot summary must be an object")
        name = slot.get("name")
        if not save_slots.valid_slot_name(name):
            raise ValueError(f"invalid slot name: {name!r}")
        count = slot.get("suspectedCount")
        if not isinstance(count, int) or isinstance(count, bool) \
                or count < 0:
            raise ValueError(
                f"slot {name} suspectedCount must be a count only")
        _validate_chain(slot)
        names.append(name)
    if len(names) != len(set(names)):
        raise ValueError("duplicate slot names in space payload")
    slot_count = payload.get("slotCount", len(slots))
    if slot_count != len(slots):
        raise ValueError("slotCount does not match slots")
    return {"slots": slots, "slotCount": len(slots), "errors": errors}


def lifecycle_space_payload(action, *names, root=None):
    """Run one local lifecycle action, return validated space args."""
    if action not in ACTIONS:
        raise ValueError(f"unknown lifecycle action: {action!r}")
    for name in names:
        if not save_slots.valid_slot_name(name):
            raise ValueError(f"invalid slot name: {name!r}")
    payload = lifecycle_payload(action, *names, root=root)
    return validate_space_payload(payload)


def current_space_payload(root=None):
    return validate_space_payload(space_payload(root=root))


def lifecycle_on_summaries(payload, action, source, target=None):
    """Rename, copy, or delete inside a summaries payload.

    Mirrors the file lifecycle rules: name guard on every name,
    source must exist, target must not exist, same name rejected.
    Returns a new validated payload, the input is not mutated.
    """
    if action not in ACTIONS:
        raise ValueError(f"unknown lifecycle action: {action!r}")
    names = [source] if action == "delete" else [source, target]
    for name in names:
        if not save_slots.valid_slot_name(name):
            raise ValueError(f"invalid slot name: {name!r}")
    if action != "delete" and source == target:
        raise ValueError("source and target slot names must differ")
    result = copy.deepcopy(validate_space_payload(payload))
    slots = {slot["name"]: slot for slot in result["slots"]}
    if source not in slots:
        raise FileNotFoundError(f"no save slot named {source}")
    if action == "delete":
        del slots[source]
    else:
        if target in slots:
            raise FileExistsError(f"save slot already exists: {target}")
        moved = copy.deepcopy(slots[source])
        moved["name"] = target
        if action == "rename":
            del slots[source]
        slots[target] = moved
    result["slots"] = [slots[name] for name in sorted(slots)]
    result["slotCount"] = len(result["slots"])
    return validate_space_payload(result)


def verify_readback(state, expected):
    """Check a get_state read back against the payload just written.

    Accepts the space get_state shape (save_slots, save_slot_count,
    save_slot_errors) or a plain payload shape. Names, count, per
    slot suspectedCount, and chain summary must match, and no suspected or hidden
    fact IDs may appear anywhere in the slot summaries.
    """
    expected = validate_space_payload(expected)
    if not isinstance(state, dict):
        raise ValueError("read back state must be an object")
    slots = state.get("save_slots", state.get("slots"))
    if not isinstance(slots, list):
        raise ValueError("read back carries no slot summaries")
    forbidden = _forbidden_paths(slots)
    if forbidden:
        raise ValueError(
            "read back leaked suspected fact IDs: "
            + ", ".join(forbidden))
    count = state.get("save_slot_count", state.get("slotCount",
                                                     len(slots)))
    problems = []
    if count != expected["slotCount"] or len(slots) != len(
            expected["slots"]):
        problems.append(
            f"slot count {count} does not match "
            f"{expected['slotCount']}")
    read = {slot.get("name"): slot for slot in slots
            if isinstance(slot, dict)}
    for slot in expected["slots"]:
        name = slot["name"]
        if name not in read:
            problems.append(f"slot {name} missing from read back")
        elif read[name].get("suspectedCount") != slot["suspectedCount"]:
            problems.append(
                f"slot {name} suspectedCount "
                f"{read[name].get('suspectedCount')} does not match "
                f"{slot['suspectedCount']}")
        elif any(read[name].get(field) != slot.get(field)
                 for field in ("chainPlan", "chainIndex",
                               "chainLength", "chainRemaining")):
            problems.append(
                f"slot {name} chain summary does not match "
                f"read back")
    extra = sorted(set(read) - {s["name"] for s in expected["slots"]})
    if extra:
        problems.append("unexpected slots in read back: "
                        + ", ".join(extra))
    if problems:
        raise ValueError("; ".join(problems))
    return True


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    command = argv[0] if argv else "list"
    try:
        if command == "list" and len(argv) == 1:
            print(json.dumps(current_space_payload(), indent=2))
            return 0
        if command in ("rename", "copy") and len(argv) == 3:
            print(json.dumps(
                lifecycle_space_payload(command, argv[1], argv[2]),
                indent=2))
            return 0
        if command == "delete" and len(argv) == 2:
            print(json.dumps(
                lifecycle_space_payload(command, argv[1]), indent=2))
            return 0
    except (ValueError, FileNotFoundError, FileExistsError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    print("usage: save_slot_space.py [list | rename OLD NEW | "
          "copy OLD NEW | delete NAME]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
