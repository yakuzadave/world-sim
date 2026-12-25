---
id: vantarum.synthesis.campaign_state_schema_29
type: synthesis
name: Vantarum Campaign State Schema Proposal
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/campaign
---

# Vantarum Campaign State Schema Proposal

Queue item 3, drafted 2026-12-25 from adopted defaults. Proposal, Dave approval call before playtest.

## Frontmatter schema

```yaml
id: campaign.active_campaign
type: campaign
name: Campaign State
status: draft
known: true
sessionCount: 0
sceneCount: 0
currentLocationId: ""
currentRouteId: ""
clocks:
  heat: 0
  toxicity: 0
discoveredFactIds: []
suspectedFactIds: []
factionStanding: {}
debts: []
armedTriggerIds: []
triggerCooldowns: {}
characterResources: {}
lastEventId: ""
export:
  voyage: false
  bespoke: true
```

## Field rules

- Clocks integers 0 to 10. Threshold fiction at 3, 6, 10, crisis resets clock to 6 after trigger fires.
- Discovered and suspected fact IDs resolve to fact objects. Renderer sees discovered only. Suspected facts may be hinted, never confirmed in player text.
- Faction standing integers, negative hostile, zero unknown or neutral, positive leverage. Standing changes only through committed events.
- Debts list of objects: creditorId, amountScrip, favor, dueCondition, collateral, status open, called, paid, forged.
- Armed triggers list, cooldowns map trigger ID to scenes remaining. Recurring triggers rearm after cooldown, non-recurring need flag event.
- Character resources map resource ID to current and maximum. Maximum from adopted formula, 4 plus average contributors rounded down, plus 1 per level.
- Last event ID points to event log head. Every state change has event, no direct mutation.

## Body sections

Overview, Current Focus, Active Pressures, Open Debts, Faction Standing Notes, Next Pressures. Body is human summary, frontmatter is machine truth, validator checks agreement on clocks and counts.

## Validator rules proposed

Clock range, fact IDs resolve, standing keys are faction IDs, debt creditor IDs resolve, armed trigger IDs resolve, resource currents within maximum, session count matches session notes, last event exists.
