---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- toxicity clock reaches 10
cooldownScenes: 2
effects:
- clinic care at a debt price, Toxin Flush at a hard cost, or collapse in a bad place
- toxicity clock resets to 6 after the crisis resolves
export:
  bespoke: true
  voyage: true
id: trigger.toxicity_clinic_or_collapse
known: true
name: Clinic or Collapse
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: create_complication('clinic_or_collapse'); reset_pressure('resource.toxicity',
  6)
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 10
thresholdClock: resource.toxicity
type: trigger
---

Toxicity crisis. The choice is who owns the recovery: a clinic with a ledger, the character's own ugly purgative timing, or whoever finds the body. Afterward the clock resets to 6. The dose is managed, not gone.
