"""Contract validator universal and type fields."""
import json
from corpus_loader import load_objects

UNIVERSAL = ["id","type","name","status","known","export","tags"]
TYPE_FIELDS = {
"ability":["requirements","cooldownScenes"],"skill":["attribute"],
"trigger":["conditionKind","cooldownScenes"],"attribute":["shortName"],
"resource":["name"],"region":["name"],"location":["visualTags"],
"route":["distance"],"table":["rollFormula"],"faction":["wants","sells"],
"npc":["demand","tell","cannotLose"],"archetype":["startingSkillId"],
"item":["cost","itemType"],"trait":["name"],"quest":["name"],"realm":["name"]}

def validate():
    errors = []
    for path, post in load_objects():
        for field in UNIVERSAL + TYPE_FIELDS.get(post.get("type"), []):
            if post.get(field) in (None, "", []):
                errors.append({"id": post.get("id"), "missing": field})
        if post.get("status") == "draft" and post.get("export", {}).get("voyage"):
            errors.append({"id": post["id"], "missing": "draft voyage leak"})
    return {"objects": len(load_objects()), "errors": errors, "errorCount": len(errors)}

if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
