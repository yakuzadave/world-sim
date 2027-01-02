---
bonus: 1
conditions:
- the patient can hear a count, a verse, or a tapped rhythm, and the crew can keep hands on the wound for a full scene
cooldown: 2
cooldownScenes: 2
costs:
- the counter is named in the choir house book as answerable for the patient until the next ration bell
description: Keep a wounded patient breathing on a counted verse while hands do the rough work, so shock does not take them before a patch, a clinic, or a quieter room can.
effectKind: wound_treatment
export:
  bespoke: true
  voyage: false
id: ability.count_the_breaths
known: true
name: Count the Breaths
origin: claude_draft
prerequisites:
- skill.answer_the_verse
requirements:
- skill.answer_the_verse
status: draft
tags:
- vantarum/ability
target: patient
timing: scene
type: ability
---

# Count the Breaths

Keep a wounded patient breathing on a counted verse while hands do the rough work, so shock does not take them before a patch, a clinic, or a quieter room can.

## Use When

- A striker is down at a gate step or a wage window, still conscious, and the bleeding is manageable but the breathing is not. The count gives the patient one job, and the crew a tempo for pressure, lifting, and carrying.
- A clinic is too far, too watched, or too expensive this scene, and the patient has to arrive there still answering.

## Design Notes

Draft content expansion batch fifteen. Wound treatment had one ability, Black Clinic Hands, and it works in a rest scene with ugly tools and no permission. This works in the scene itself, with no tools beyond a voice the patient can follow. It stabilizes. It does not close anything, and the choir house book remembers who counted.
