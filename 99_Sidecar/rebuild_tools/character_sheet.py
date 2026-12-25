"""Character sheet from archetype, point buy, resources."""
import argparse, json
from corpus_loader import by_id

ATTRIBUTES = ["movement","weapon_skill","ballistic_skill","strength","toughness","wounds","initiative","attacks","leadership","cool","willpower","intellect"]
CONTRIBUTORS = {"stamina":["movement","weapon_skill","strength","attacks"],
"focus":["ballistic_skill","initiative","willpower","intellect"],
"wounds":["toughness","wounds"],"morale":["cool","leadership"]}

def sheet(archetype_id, boosts=None):
    objs = by_id(); arch = objs[archetype_id]
    attrs = {a: 3 for a in ATTRIBUTES}
    for a in boosts or []: attrs[a] += 1
    resources = {name: 4 + sum(attrs[a] for a in group)//len(group)
                 for name, group in CONTRIBUTORS.items()}
    return {"archetype": arch.get("name"), "attributes": attrs,
            "pointsSpent": sum(v-3 for v in attrs.values()), "resources": resources,
            "startingSkill": arch.get("startingSkillId"), "startingTrait": arch.get("startingTraitId"),
            "kit": arch.get("startingItemIds"), "debts": []}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("archetype")
    ap.add_argument("--boost", action="append", default=[])
    args = ap.parse_args(); print(json.dumps(sheet(args.archetype, args.boost), indent=2))

if __name__ == "__main__":
    main()
