---
bonus: 1
conditions:
- a wage queue, toll queue, or clinic line within earshot and time for the line to talk itself into one story
cooldown: 2
cooldownScenes: 2
costs:
- the crew is named in the queue story as the ones who were standing at the window when it started
description: Let a waiting queue talk until its separate complaints settle into one story, then carry that story to the window, the warden, or the next lane as if the queue had agreed it out loud.
effectKind: rumor
export:
  bespoke: true
  voyage: false
id: ability.let_the_queue_talk
known: true
name: Let the Queue Talk
origin: claude_draft
prerequisites:
- skill.hold_the_chit_window
requirements:
- skill.hold_the_chit_window
status: draft
tags:
- vantarum/ability
target: faction
timing: scene
type: ability
---

# Let the Queue Talk

Let a waiting queue talk until its separate complaints settle into one story, then carry that story to the window, the warden, or the next lane as if the queue had agreed it out loud.

## Use When

- A wage queue at the Furnace Wage Guard is trading heat incident stories while the chit window stays shut, and the crew needs the queue version settled before Grat Husk settles it for them.
- A toll line believes three different prices were charged at the same gate, and one shared story would cost the warden more than any single complaint.

## Design Notes

Draft content expansion batch fourteen. Rumor had one ability, Seed the Market Lie, and it plants a falsehood. This one harvests a story a queue is already telling itself. It does not make the story true. It makes the story shared, which is harder to stamp over.
