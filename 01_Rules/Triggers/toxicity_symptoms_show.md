---
armedByDefault: true
conditionKind: clock_threshold
conditions:
- toxicity clock reaches 3
cooldownScenes: 2
effects:
- 'visible symptoms: cough, rash, shaking hands, chemical sweat'
- social scenes notice, and clinics smell a customer
export:
  bespoke: true
  voyage: true
id: trigger.toxicity_symptoms_show
known: true
name: Symptoms Show
origin: claude_draft
promoted: '2026-12-25'
recurring: true
script: flag('symptoms_visible'); create_complication('visible_contamination')
status: ready
tags:
- vantarum/trigger
- expansion/threshold
thresholdAt: 3
thresholdClock: resource.toxicity
type: trigger
---

Toxicity threshold 3. The poison stops being private. Other people can read it on the character, and some of them price accordingly.
