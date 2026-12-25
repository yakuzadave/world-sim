"""Generate missing Vantarum templates in authored Templater format.

Templates follow received format: title generated ID, draft status,
created and updated dates, export flags, tags, body sections.
Improvements carried from intake: draft defaults Voyage export false,
camelCase ID fields, difficulty on checks, stable ID links beside wiki links.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "corpus" / "08_Templates"
SLUG = '<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>'
TITLE = "<% tp.file.title %>"
DATE = '<% tp.date.now("YYYY-MM-DD") %>'


def head(kind, fields, known="false", voyage="false"):
    lines = [
        "---",
        f"id: {kind}.{SLUG}",
        f"type: {kind}",
        f'name: "{TITLE}"',
        "status: draft",
        f"known: {known}",
    ]
    lines += fields
    lines += [
        f"created: {DATE}",
        f"updated: {DATE}",
        "export:",
        f"  voyage: {voyage}",
        "  bespoke: true",
        "tags:",
        f"  - vantarum/{kind}",
        "---",
        "",
        f"# {TITLE}",
        "",
    ]
    return "\n".join(lines)


TEMPLATES = {
    "Ability.md": head("ability", [
        "description: \"\"",
        "requirements: []",
        "bonus: 1",
        "cooldown: 2",
        "timing: \"\"",
        "target: \"\"",
        "effectKind: \"\"",
        "hiddenInfo: \"\"",
    ]) + """## Description
> [!info] What the ability does in fiction.

## Use When
-

## Cost
-

## Failure Complications
-

## Hidden Info
> [!secret]
>
""",
    "Attribute.md": head("attribute", [
        "displayName: \"\"",
        "shortName: \"\"",
        "defaultValue: 3",
        "lowThreshold: 2",
        "maxStartingValue: 5",
        "modifierAmount: 1",
        "modifiesResource: \"\"",
        "modifiesResourceId: \"\"",
    ], known="true") + """## Definition
One sentence. What this attribute governs at the table.

## Low Trait
What value 2 or below looks like in play.

## High Trait
What value 5 looks like in play.
""",
    "Resource.md": head("resource", [
        "resourceClass: character_resource",
        "initialValue: 4",
        "maxValue: 4",
        "gainPerLevel: 1",
        "rechargeRate: 1",
        "restMultiplier: 2",
        "isHealth: false",
        "color: \"\"",
        "contributors: []",
        "thresholds: []",
        "reliefActions: []",
    ], known="true") + """## Description
> [!info] What this resource represents and what spends it.

## Recovery
How it returns, and what it costs.

## Thresholds
Pressure clocks only. What fiction fires at 3, 6, and 10.
""",
    "Trigger.md": head("trigger", [
        "conditions: []",
        "effects: []",
        "script: \"\"",
        "recurring: true",
        "cooldownScenes: 1",
        "hiddenInfo: \"\"",
    ]) + """## Conditions
- Fictional, state, or schedule. Say which kind each condition is.

## Effects
-

## Referee Notes
Create a choice, not a punishment spiral. Name the exits.

## Hidden Info
> [!secret]
>
""",
    "Region.md": head("region", [
        "basicInfo: \"\"",
        "x: 0",
        "y: 0",
        "realm: \"[[Vantarum Hive]]\"",
        "realmId: realm.vantarum_hive",
        "factions: []",
        "factionIds: []",
        "hiddenInfo: \"\"",
        "imageUrl: \"\"",
    ]) + """## Description

## Public Texture
Concrete images a resident would name. No boilerplate.

## Scene Pressures
-

## Hidden Info
> [!secret]
>
""",
    "Route.md": head("route", [
        "from: \"\"",
        "fromId: \"\"",
        "to: \"\"",
        "toId: \"\"",
        "distance: 2",
        "owner: \"\"",
        "ownerId: \"\"",
        "toll: \"\"",
        "hazard: \"\"",
        "pressureClock: heat",
        "hiddenInfo: \"\"",
    ], known="true") + """## Description
How people actually travel this route, and who watches it.

## Toll
What passage costs. Scrip is the exception, favors and filters are normal.

## Hazard
What goes wrong here, and which clock it moves.

## Hidden Info
> [!secret]
>
""",
    "Item.md": head("item", [
        "category: Tool",
        "slot: \"\"",
        "valueScrip: 0",
        "damage: \"\"",
        "damageType: \"\"",
        "armor: 0",
        "uses: 0",
        "faction: \"\"",
        "factionId: \"\"",
        "hiddenInfo: \"\"",
    ]) + """## Description
> [!info] What it looks like, who makes it, what it smells of.

## Use
-

## Cost Of Ownership
Permits, maintenance, ammunition, filters, debt.

## Hidden Info
> [!secret]
>
""",
    "Trait.md": head("trait", [
        "traitKind: burden",
        "source: \"\"",
        "effect: \"\"",
        "faction: \"\"",
        "factionId: \"\"",
        "hiddenInfo: \"\"",
    ]) + """## Description
> [!info] What carrying this trait looks like in public.

## Effect
When it helps, when it costs, which clock or standing it moves.

## Removal
What it takes to shed this trait, and who profits.

## Hidden Info
> [!secret]
>
""",
    "Quest.md": head("quest", [
        "client: \"\"",
        "clientId: \"\"",
        "pressure: \"\"",
        "location: \"\"",
        "locationId: \"\"",
        "obstacle: \"\"",
        "factions: []",
        "factionIds: []",
        "noncombatRoute: \"\"",
        "consequence: \"\"",
        "reward: \"\"",
        "hiddenInfo: \"\"",
    ]) + """## Brief
Concrete client or pressure. No predetermined destiny.

## Obstacle
Practical problem at the location, not abstract difficulty.

## Conflicting Interests
At least two factions or NPCs who want different outcomes.

## Noncombat Route
-

## Consequence
What changes in reputation, territory, resources, access, or relationships.

## Hidden Info
> [!secret]
>
""",
    "Character.md": head("character", [
        "archetype: \"\"",
        "level: 1",
        "xp: 0",
        "attributes: {}",
        "skills: []",
        "abilities: []",
        "traits: []",
        "items: []",
        "scrip: 0",
        "factionStanding: {}",
        "debts: []",
        "hiddenInfo: \"\"",
    ], known="true") + """## Description
> [!info] Who they are, what they need, what they cannot afford to lose.

## Resources
Wounds, stamina, morale, focus. Current against maximum, maximum is 4 plus average contributors.

## Debts And Favors
Who can call, what they can demand, when it comes due.

## Hidden Info
> [!secret]
>
""",
    "Event.md": head("event", [
        "campaign: \"[[Campaign State]]\"",
        "campaignId: campaign.active_campaign",
        "sessionId: \"\"",
        "sceneId: \"\"",
        "actor: \"\"",
        "actorId: \"\"",
        "kind: \"\"",
        "deltas: []",
        "clockChanges: {}",
        "factIds: []",
        "validatorStatus: proposed",
        "repairAttempts: 0",
    ], known="true") + """## Proposal
What the agent proposes, in fiction first.

## Deltas
Typed changes only. Resources, clocks, standing, debts, facts, items.

## Validation
Accepted, repaired, or rejected, with reason code.

## Narration Constraints
What Renderer may say. Visible facts only, hidden facts stay GM side.
""",
    "Debt.md": head("debt", [
        "creditor: \"\"",
        "creditorId: \"\"",
        "debtor: \"\"",
        "debtorId: \"\"",
        "amountScrip: 0",
        "favor: \"\"",
        "dueCondition: \"\"",
        "collateral: \"\"",
        "statusNote: open",
        "hiddenInfo: \"\"",
    ]) + """## Terms
What was borrowed, what repayment looks like, who witnessed it.

## Collection
How the creditor collects, and what refusal costs.

## Hidden Info
> [!secret]
> Forged, duplicated, or load-bearing. Say which.
""",
    "Table.md": head("table", [
        "tableKind: encounter",
        "rollFormula: \"1d6\"",
        "location: \"\"",
        "locationId: \"\"",
        "faction: \"\"",
        "factionId: \"\"",
        "hiddenInfo: \"\"",
    ], known="true") + """## Purpose
What question this table answers, and when to roll it.

## Results
| Roll | Outcome | Trigger or faction |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |

## Interpretation
Outcomes name people, machines, routes, or ledgers. No abstract difficulty.

## Hidden Info
> [!secret]
>
""",
    "Dockyard.md": head("dockyard", [
        "location: \"\"",
        "locationId: \"\"",
        "operator: \"\"",
        "operatorId: \"\"",
        "capacity: \"\"",
        "services: []",
        "hiddenInfo: \"\"",
    ]) + """## Yard Profile
Sump boats, ash convoys, lift cars. What gets repaired here and what waits.

## What Can Be Done Here
- **Repairs:**
- **Refit:**
- **Salvage:**
- **Typical turnaround:**

## Access And Cost
- **Who gets priority:**
- **Payment accepted:**
- **Permits:**
- **What is hard to acquire:**

## People And Problems
- **Yardmaster:**
- **Current bottleneck:**
- **Complication or opportunity:**

## Hidden Info
> [!secret]
>
""",
    "Peoples.md": head("peoples", [
        "homeRegion: \"\"",
        "homeRegionId: \"\"",
        "traits: []",
        "faction: \"\"",
        "factionId: \"\"",
        "hiddenInfo: \"\"",
    ]) + """## Overview
> Who they are in the hive, and what work the city assigns them.

## Body And Adaptation
Vat grown, sump adapted, spire bred, ash scarred. Concrete, not decorative.

## Culture And Society
Kinship, debt, worship, food, names.

## Relations
Which factions court them, tax them, or hunt them.

## Hidden Info
> [!secret]
>
""",
    "Rumor.md": head("rumor", [
        "origin: \"\"",
        "originId: \"\"",
        "subject: \"\"",
        "subjectId: \"\"",
        "truth: unknown",
        "spreadTo: []",
        "spreadToIds: []",
        "hiddenInfo: \"\"",
    ]) + """## The Rumor
What people are saying, in the words they would use.

## Who Benefits
Who gains if it spreads, who pays if it lands.

## Spread
Where it travels next, and what scene carries it.

## Hidden Info
> [!secret]
> True, false, or load-bearing. Say which.
""",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in TEMPLATES.items():
        dest = OUT / name
        if dest.exists():
            print(f"skip existing {name}")
            continue
        dest.write_text(text, encoding="utf-8")
        print(f"wrote {name}")


if __name__ == "__main__":
    main()
