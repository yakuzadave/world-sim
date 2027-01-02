---
bonus: 1
conditions:
- a filter row, sieve row, or sorted pile of stamped tags, chits, or receipts within reach and time to work it tag by tag
cooldown: 2
cooldownScenes: 2
costs:
- the crew stays at the row until the count is signed in the pouch knot, and anyone watching learns which row the crew cared about
description: Work a filter row or sorted pile tag by tag and read what the stamps say about where the pile came from, who handled it, and what is missing from the sequence.
effectKind: information
export:
  bespoke: true
  voyage: false
id: ability.read_the_tag_row
known: true
name: Read the Tag Row
origin: claude_draft
prerequisites:
- skill.count_the_tags
requirements:
- skill.count_the_tags
status: draft
tags:
- vantarum/ability
target: location
timing: scene
type: ability
---

# Read the Tag Row

Work a filter row or sorted pile tag by tag and read what the stamps say about where the pile came from, who handled it, and what is missing from the sequence.

## Use When

- One filter row at the Bone Filter Fields keeps catching stamped bone tags in a sequence with a gap in it, and Toma Bone-Dust wants the gap read before a Helix patrol reads the row first.
- A toll clerk hands over a bag of returned chits and the sequence says more than the clerk does.

## Design Notes

Draft content expansion batch thirteen. Information had two abilities, Read the Paint and Answer the Idle Prayer, and both read places and people. This reads piles, which is how the Bone Dust Reclaimers prove anything. It says what a sequence is missing. It does not say who took it.
