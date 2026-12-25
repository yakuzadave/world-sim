"""Character creation check. Point buy, low and high traits, resources."""
import argparse, json

ATTRIBUTES = ["movement", "weapon_skill", "ballistic_skill", "strength",
              "toughness", "wounds", "initiative", "attacks",
              "leadership", "cool", "willpower", "intellect"]
CONTRIBUTORS = {
    "stamina": ["movement", "weapon_skill", "strength", "attacks"],
    "focus": ["ballistic_skill", "initiative", "willpower", "intellect"],
    "wounds": ["toughness", "wounds"],
    "morale": ["cool", "leadership"],
}

def check(values):
    errors, spent = [], 0
    for attr in ATTRIBUTES:
        v = values.get(attr, 3)
        if not 1 <= v <= 5:
            errors.append(f"{attr} value {v} outside 1 to 5")
        spent += {1: -2, 2: -1, 3: 0, 4: 1, 5: 2}.get(v, 0)
    if spent > 8:
        errors.append(f"point buy spent {spent} over budget 8")
    resources = {r: 4 + sum(values.get(a, 3) for a in attrs) // len(attrs)
                 for r, attrs in CONTRIBUTORS.items()}
    traits = [f"low:{a}" for a in ATTRIBUTES if values.get(a, 3) <= 2]
    traits += [f"high:{a}" for a in ATTRIBUTES if values.get(a, 3) == 5]
    return {"valid": not errors, "errors": errors, "pointsSpent": spent,
            "pointsLeft": 8 - spent, "resources": resources, "attributeTraits": traits}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", action="append", default=[], help="attribute=value")
    args = ap.parse_args()
    values = {k: int(v) for k, v in (s.split("=") for s in args.set)}
    print(json.dumps(check(values), indent=2))

if __name__ == "__main__":
    main()
