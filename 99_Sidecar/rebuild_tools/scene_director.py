"""Scene director. Packet in, deterministic event proposals out."""
import argparse, json, random
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

def load_by_id():
    objs = {}
    for p in CORPUS.rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p)
        if post.get("id"):
            objs[post["id"]] = post
    return objs

def direct(location_id, heat=0, toxicity=0, seed=7):
    objs = load_by_id()
    loc = objs[location_id]
    rng = random.Random(seed)
    factions = loc.get("factionIds") or []
    npcs = [o for o in objs.values() if o.get("type") == "npc"
            and o.get("locationId") == location_id]
    proposals = []
    if factions:
        f = objs.get(factions[0])
        if f:
            proposals.append({"kind": "faction_move", "factionId": f["id"],
                              "move": (f.get("escalation") or ["watch"])[0] if isinstance(f.get("escalation"), list) else f.get("escalation"),
                              "wants": f.get("wants")})
    for npc in npcs[:2]:
        proposals.append({"kind": "npc_demand", "npcId": npc["id"],
                          "demand": npc.get("demand"), "tell": npc.get("tell")})
    clock = "heat" if heat >= toxicity else "toxicity"
    proposals.append({"kind": "clock_pressure", "clock": clock,
                      "current": max(heat, toxicity),
                      "suggestion": rng.choice(["witness arrives", "toll raised", "bad air bloom", "quota siren"])})
    return {"locationId": location_id, "location": loc.get("name"),
            "visualTags": loc.get("visualTags"), "hiddenFactCount": len(loc.get("hiddenFacts") or []),
            "proposals": proposals, "seed": seed}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("location_id"); ap.add_argument("--heat", type=int, default=0)
    ap.add_argument("--toxicity", type=int, default=0); ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    print(json.dumps(direct(args.location_id, args.heat, args.toxicity, args.seed), indent=2))

if __name__ == "__main__":
    main()
