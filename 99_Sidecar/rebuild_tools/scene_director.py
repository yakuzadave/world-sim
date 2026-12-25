"""Scene director. Packet in, deterministic event proposals out.

Proposals only. Nothing here commits state. Campaign state and the
runtime validator decide what becomes an event. Hidden facts surface
as a count only, never as text.
"""
import argparse, json, random
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
THRESHOLDS = (3, 6, 10)
SUGGESTIONS = ["witness arrives", "toll raised", "bad air bloom", "quota siren"]


def load_by_id():
    objs = {}
    for p in sorted(CORPUS.rglob("*.md")):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs[post["id"]] = post
    return objs


def _check_clock(name, value):
    if not isinstance(value, int) or not 0 <= value <= 10:
        raise ValueError(f"{name} clock must be an integer from 0 to 10, got {value!r}")


def _threshold_proposals(objs, clock, current):
    """Armed threshold triggers for one clock, highest met threshold only."""
    met = []
    for obj in objs.values():
        if obj.get("type") != "trigger" or not obj.get("armedByDefault"):
            continue
        if obj.get("thresholdClock") != f"resource.{clock}":
            continue
        at = obj.get("thresholdAt")
        if isinstance(at, int) and at <= current:
            met.append((at, obj["id"]))
    if not met:
        return []
    at, trigger_id = max(met)
    return [{"kind": "threshold_trigger", "clock": clock, "current": current,
             "thresholdAt": at, "triggerId": trigger_id,
             "cooldownScenes": objs[trigger_id].get("cooldownScenes")}]


def direct(location_id, heat=0, toxicity=0, seed=7):
    _check_clock("heat", heat)
    _check_clock("toxicity", toxicity)
    objs = load_by_id()
    if location_id not in objs:
        raise ValueError(f"unknown location {location_id}")
    loc = objs[location_id]
    rng = random.Random(seed)
    proposals = []

    for faction_id in sorted(loc.get("factionIds") or []):
        faction = objs.get(faction_id)
        if not faction:
            continue
        escalation = faction.get("escalation")
        move = escalation[0] if isinstance(escalation, list) and escalation else escalation
        proposals.append({"kind": "faction_move", "factionId": faction_id,
                          "move": move, "wants": faction.get("wants")})

    npcs = sorted(
        (o for o in objs.values()
         if o.get("type") == "npc" and o.get("locationId") == location_id),
        key=lambda o: o["id"])
    for npc in npcs[:2]:
        proposals.append({"kind": "npc_demand", "npcId": npc["id"],
                          "demand": npc.get("demand"), "tell": npc.get("tell")})

    clocks = {"heat": heat, "toxicity": toxicity}
    for clock in ("heat", "toxicity"):
        proposals.extend(_threshold_proposals(objs, clock, clocks[clock]))

    leading = "heat" if heat >= toxicity else "toxicity"
    current = clocks[leading]
    proposals.append({
        "kind": "clock_pressure", "clock": leading, "current": current,
        "nextThreshold": next((t for t in THRESHOLDS if t > current), None),
        "suggestion": rng.choice(SUGGESTIONS)})

    return {"locationId": location_id, "location": loc.get("name"),
            "visualTags": loc.get("visualTags") or [],
            "areas": sorted((loc.get("areas") or {}).keys())
                     if isinstance(loc.get("areas"), dict) else loc.get("areas") or [],
            "hiddenFactCount": len(loc.get("hiddenFacts") or []),
            "clocks": clocks, "proposals": proposals, "seed": seed}


def main():
    ap = argparse.ArgumentParser(description="Vantarum scene director")
    ap.add_argument("location_id")
    ap.add_argument("--heat", type=int, default=0)
    ap.add_argument("--toxicity", type=int, default=0)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    try:
        packet = direct(args.location_id, args.heat, args.toxicity, args.seed)
    except ValueError as exc:
        raise SystemExit(str(exc))
    print(json.dumps(packet, indent=2))


if __name__ == "__main__":
    main()
