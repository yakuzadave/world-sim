---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- heat clock reaches 6
cooldownScenes: 2
effects:
- patrol patterns change around the character's known routes
- a faction with enclosure ties offers to make the paper go away, for a price
export:
  bespoke: true
  voyage: true
id: trigger.heat_warrant_pattern
known: true
name: Warrant Pattern
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: flag('warrant_pattern'); create_opportunity_or_pressure('paper_trouble')
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 6
thresholdClock: resource.heat
type: trigger
---

Heat threshold 6. The city stops reacting and starts planning. Routes that were safe get watched, and mercy gets a price list.
