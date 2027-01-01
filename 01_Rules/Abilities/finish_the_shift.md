---
bonus: 1
conditions:
- the character is wounded and the work in front of them has a visible end, a door,
  a bench, or a bell
cooldown: 2
cooldownScenes: 2
costs:
- stamina spent in plain sight, and somebody who saw the limp will ask about it later
description: Keep a wounded body moving to the end of the task at walking pace for
  one scene.
effectKind: endurance_pressure
export:
  bespoke: true
  voyage: true
id: ability.finish_the_shift
known: true
name: Finish the Shift
origin: claude_draft
prerequisites:
- skill.walk_it_off
promoted: '2026-12-31'
requirements:
- skill.walk_it_off
status: ready
tags:
- vantarum/ability
target: self
timing: scene
type: ability
---

# Finish the Shift

Keep a wounded body moving to the end of the task at walking pace for one scene.

## Use When

- A carry, a queue, or a stair stands between the character and treatment, and stopping halfway costs more than the walk.
- The crew is watching and the count has to come out right before anyone sits.

## Design Notes

Draft content expansion batch six. The endurance half of Walk It Off, priced in stamina and in being seen to limp. It moves the body, it does not mend it.
