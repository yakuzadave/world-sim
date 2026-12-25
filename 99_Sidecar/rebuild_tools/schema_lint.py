"""Schema lint per type. Required fields, parallel arrays, empty census."""
import json
from collections import Counter
from pathlib import Path
import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
REQUIRED = {
    "ability": ["prerequisites", "costs", "conditions", "timing", "target", "effectKind"],
    "faction": ["wants", "sells", "escalation"],
    "npc": ["demand", "tell", "cannotLose"],
    "quest": ["clientId", "pressure", "locationId", "obstacle", "factionIds", "noncombatRoute", "consequence"],
    "archetype": ["startingSkillId", "startingTraitId", "startingItemIds", "pointBuy"],
    "table": ["tableKind", "rollFormula"],
    "route": ["fromId", "toId"],
    "location": ["visualTags", "regionId"],
}
PARALLEL = [("conflicts", "conflictIds"), ("factions", "factionIds")]
# Optional wiki link plus ID pairs. ID alone is fine, NPC and table precedent.
# A present field must be filled, and a wiki link requires its ID.
# Empty faction fields cleaned 2026-12-25, item 65.
PAIRED = [("faction", "factionId")]

def lint(corpus=CORPUS):
    errors, empty = [], Counter()
    count = 0
    for p in Path(corpus).rglob("*.md"):
        if "08_Templates" in p.parts:
            continue
        post = frontmatter.load(p); count += 1
        for field in REQUIRED.get(post.get("type"), []):
            if field not in post.metadata:
                errors.append(f"{post.get('id')} missing {field}")
        for a, b in PARALLEL:
            if a in post.metadata and b in post.metadata:
                if len(post[a] or []) != len(post[b] or []):
                    errors.append(f"{post.get('id')} parallel {a} {b} length mismatch")
        for a, b in PAIRED:
            present_empty = any(
                field in post.metadata and not post.metadata.get(field)
                for field in (a, b)
            )
            wiki_without_id = bool(post.metadata.get(a)) and not post.metadata.get(b)
            if present_empty or wiki_without_id:
                errors.append(f"{post.get('id')} paired {a} {b} present fields must be filled, wiki requires ID")
        for k, v in post.metadata.items():
            if v in ("", [], {}, None):
                empty[k] += 1
    return {"objects": count, "errors": errors, "emptyFields": dict(empty.most_common())}

if __name__ == "__main__":
    print(json.dumps(lint(), indent=2))
