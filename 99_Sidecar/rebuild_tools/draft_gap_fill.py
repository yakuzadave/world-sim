"""Draft gap fill objects with python-frontmatter.

Muse authored drafts, status draft, bespoke only, origin marked. Threshold
triggers for heat and toxicity at 3, 6, and 10, plus the two missing
attribute notes. Nothing here is canon until Dave promotes it.
"""

from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus" / "01_Rules"

THRESHOLDS = [
    {
        "id": "trigger.heat_description_taken",
        "name": "Description Taken",
        "clock": "resource.heat",
        "at": 3,
        "conditions": ["heat clock reaches 3"],
        "effects": [
            "a lookout, clerk, or camera takes a usable description",
            "the next checkpoint or toll scene starts suspicious",
        ],
        "script": "flag('description_taken'); create_complication('checkpoint_suspicion')",
        "body": "Heat threshold 3. Attention becomes a record. Someone can now describe the character to someone with a stamp, a patrol route, or a grudge.",
    },
    {
        "id": "trigger.heat_warrant_pattern",
        "name": "Warrant Pattern",
        "clock": "resource.heat",
        "at": 6,
        "conditions": ["heat clock reaches 6"],
        "effects": [
            "patrol patterns change around the character's known routes",
            "a faction with enclosure ties offers to make the paper go away, for a price",
        ],
        "script": "flag('warrant_pattern'); create_opportunity_or_pressure('paper_trouble')",
        "body": "Heat threshold 6. The city stops reacting and starts planning. Routes that were safe get watched, and mercy gets a price list.",
    },
    {
        "id": "trigger.heat_enclosure_sweep",
        "name": "Enclosure Sweep",
        "clock": "resource.heat",
        "at": 10,
        "conditions": ["heat clock reaches 10"],
        "effects": [
            "Municipal Enclosure moves in force, or a faction delivers an ultimatum",
            "heat clock resets to 6 after the crisis resolves",
        ],
        "script": "flag('enclosure_sweep'); create_complication('sweep_or_ultimatum'); reset_pressure('resource.heat', 6)",
        "body": "Heat crisis. The sweep is a choice, not a capture cutscene: run, hide at a cost, surrender leverage, or let a faction spend its own heat to cover the character. Afterward the clock resets to 6. The city remembers.",
    },
    {
        "id": "trigger.toxicity_symptoms_show",
        "name": "Symptoms Show",
        "clock": "resource.toxicity",
        "at": 3,
        "conditions": ["toxicity clock reaches 3"],
        "effects": [
            "visible symptoms: cough, rash, shaking hands, chemical sweat",
            "social scenes notice, and clinics smell a customer",
        ],
        "script": "flag('symptoms_visible'); create_complication('visible_contamination')",
        "body": "Toxicity threshold 3. The poison stops being private. Other people can read it on the character, and some of them price accordingly.",
    },
    {
        "id": "trigger.toxicity_impairment_sets_in",
        "name": "Impairment Sets In",
        "clock": "resource.toxicity",
        "at": 6,
        "conditions": ["toxicity clock reaches 6"],
        "effects": [
            "one character resource maximum drops by 1 until treated or flushed",
            "Chem Resilience or Medicae can hold the line for a scene",
        ],
        "script": "call_for_skill('skill.chem_resilience'); create_complication('toxic_impairment')",
        "body": "Toxicity threshold 6. The body starts paying rent. Pick the resource the fiction points at, stamina for lungs, focus for shakes, morale for dread of the next breath.",
    },
    {
        "id": "trigger.toxicity_clinic_or_collapse",
        "name": "Clinic or Collapse",
        "clock": "resource.toxicity",
        "at": 10,
        "conditions": ["toxicity clock reaches 10"],
        "effects": [
            "clinic care at a debt price, Toxin Flush at a hard cost, or collapse in a bad place",
            "toxicity clock resets to 6 after the crisis resolves",
        ],
        "script": "create_complication('clinic_or_collapse'); reset_pressure('resource.toxicity', 6)",
        "body": "Toxicity crisis. The choice is who owns the recovery: a clinic with a ledger, the character's own ugly purgative timing, or whoever finds the body. Afterward the clock resets to 6. The dose is managed, not gone.",
    },
]

ATTRIBUTES = [
    {
        "id": "attribute.wounds",
        "name": "wounds",
        "displayName": "Wounds",
        "shortName": "W",
        "modifiesResource": "[[wounds]]",
        "modifiesResourceId": "resource.wounds",
        "body": "Wounds measures how much real harm the body can carry before survival itself is the question. It is deliberately both an attribute and a resource, the one recorded exception in validation policy.",
    },
    {
        "id": "attribute.leadership",
        "name": "leadership",
        "displayName": "Leadership",
        "shortName": "Ld",
        "modifiesResource": "[[morale]]",
        "modifiesResourceId": "resource.morale",
        "body": "Leadership measures the ability to make other people act: crews, queues, frightened clerks, and armed strangers deciding whose voice counts.",
    },
]


def write_trigger(spec):
    post = frontmatter.Post(spec["body"])
    post.metadata = {
        "id": spec["id"],
        "type": "trigger",
        "name": spec["name"],
        "status": "draft",
        "known": True,
        "origin": "claude_draft",
        "thresholdClock": spec["clock"],
        "thresholdAt": spec["at"],
        "conditions": spec["conditions"],
        "effects": spec["effects"],
        "script": spec["script"],
        "recurring": True,
        "export": {"voyage": False, "bespoke": True},
        "tags": ["vantarum/trigger", "expansion/threshold"],
    }
    slug = spec["id"].split(".", 1)[1]
    dest = CORPUS / "Triggers" / f"{slug}.md"
    dest.write_text(frontmatter.dumps(post) + "\n", encoding="utf-8")
    return dest


def write_attribute(spec):
    post = frontmatter.Post(spec["body"])
    post.metadata = {
        "id": spec["id"],
        "type": "attribute",
        "name": spec["name"],
        "displayName": spec["displayName"],
        "shortName": spec["shortName"],
        "status": "draft",
        "known": True,
        "origin": "claude_draft",
        "defaultValue": 3,
        "lowThreshold": 2,
        "maxStartingValue": 5,
        "modifierAmount": 1,
        "modifiesResource": spec["modifiesResource"],
        "modifiesResourceId": spec["modifiesResourceId"],
        "export": {"voyage": False, "bespoke": True},
        "tags": ["vantarum/attribute"],
    }
    slug = spec["id"].split(".", 1)[1]
    dest = CORPUS / "Attributes" / f"{slug}.md"
    dest.write_text(frontmatter.dumps(post) + "\n", encoding="utf-8")
    return dest


def main():
    for spec in THRESHOLDS:
        print("drafted", write_trigger(spec).relative_to(ROOT))
    for spec in ATTRIBUTES:
        print("drafted", write_attribute(spec).relative_to(ROOT))


if __name__ == "__main__":
    main()
