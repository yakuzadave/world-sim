---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- toxicity clock reaches 6
cooldownScenes: 2
effects:
- one character resource maximum drops by 1 until treated or flushed
- Chem Resilience or Medicae can hold the line for a scene
export:
  bespoke: true
  voyage: true
id: trigger.toxicity_impairment_sets_in
known: true
name: Impairment Sets In
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: call_for_skill('skill.chem_resilience'); create_complication('toxic_impairment')
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 6
thresholdClock: resource.toxicity
type: trigger
---

Toxicity threshold 6. The body starts paying rent. Pick the resource the fiction points at, stamina for lungs, focus for shakes, morale for dread of the next breath.
