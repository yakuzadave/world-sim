---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- heat clock reaches 3
cooldownScenes: 2
effects:
- a lookout, clerk, or camera takes a usable description
- the next checkpoint or toll scene starts suspicious
export:
  bespoke: true
  voyage: true
id: trigger.heat_description_taken
known: true
name: Description Taken
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: flag('description_taken'); create_complication('checkpoint_suspicion')
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 3
thresholdClock: resource.heat
type: trigger
---

Heat threshold 3. Attention becomes a record. Someone can now describe the character to someone with a stamp, a patrol route, or a grudge.
