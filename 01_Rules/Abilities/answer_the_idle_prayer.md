---
bonus: 1
conditions:
- a recovered implant, clinic bench, or reliquary row is in plain sight and the character
  can watch one full idle cycle
cooldown: 2
cooldownScenes: 2
costs:
- focus spent holding still, and an orderly marks the character as somebody who knows
  the count
description: Read one idle cycle closely enough to name the next person to move, pay,
  or be called.
effectKind: information
export:
  bespoke: true
  voyage: true
id: ability.answer_the_idle_prayer
known: true
name: Answer the Idle Prayer
origin: claude_draft
prerequisites:
- skill.read_the_idle_prayer
promoted: '2026-12-29'
requirements:
- skill.read_the_idle_prayer
status: ready
tags:
- vantarum/ability
target: scene
timing: scene
type: ability
---

# Answer the Idle Prayer

Read one idle cycle closely enough to name the next person to move, pay, or be called.

## Use When

- A reliquary row, clinic bench, or lift queue is about to break order and the crew needs the first move named before it lands.
- Two claimants swear a recovered hand is theirs, and the hand itself is tapping a count neither of them taught it.

## Design Notes

Draft content expansion batch seven. The observation half of Read the Idle Prayer, priced in focus and in being noticed by the orderlies. It names the next move, it does not open stored memory.
