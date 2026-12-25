"""Balance report ability costs skill coverage item bands trait counts."""
import json
from collections import Counter
from corpus_loader import by_type

def report():
    abilities = by_type("ability"); skills = by_type("skill")
    items = by_type("item"); traits = by_type("trait")
    return {"abilities": len(abilities),
            "abilityCooldowns": dict(Counter(a.get("cooldownScenes") for a in abilities)),
            "skills": len(skills), "skillAttributes": dict(Counter(s.get("attribute") for s in skills)),
            "items": len(items), "itemCosts": dict(Counter(i.get("cost") for i in items)),
            "traits": len(traits), "traitStatus": dict(Counter(t.get("status") for t in traits))}

if __name__ == "__main__":
    print(json.dumps(report(), indent=2, default=str))
