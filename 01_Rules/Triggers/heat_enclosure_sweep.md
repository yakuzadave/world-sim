---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- heat clock reaches 10
cooldownScenes: 2
effects:
- Municipal Enclosure moves in force, or a faction delivers an ultimatum
- heat clock resets to 6 after the crisis resolves
export:
  bespoke: true
  voyage: true
id: trigger.heat_enclosure_sweep
known: true
name: Enclosure Sweep
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: flag('enclosure_sweep'); create_complication('sweep_or_ultimatum'); reset_pressure('resource.heat',
  6)
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 10
thresholdClock: resource.heat
type: trigger
---

Heat crisis. The sweep is a choice, not a capture cutscene: run, hide at a cost, surrender leverage, or let a faction spend its own heat to cover the character. Afterward the clock resets to 6. The city remembers.
