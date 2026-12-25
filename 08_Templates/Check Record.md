---
id: check.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: check
name: "<% tp.file.title %>"
status: draft
known: true
kind: skill_check
actor: ""
actorId: ""
skill: ""
skillId: ""
attribute: ""
attributeId: ""
modifier: 0
difficulty: 10
formula: "1d20"
result: 0
margin: 0
outcome: ""
severity: 0
consequence: ""
clockChanges: {}
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/check
---

# <% tp.file.title %>

## Check
Kind is skill_check, saving_throw, combat_roll, or dice_roll. Difficulty defaults to 10.

## Roll
Formula 1d20 plus modifier. Margin is result minus difficulty.

## Outcome
Success, failure, severity 1 cost, 2 hard hit, 3 severe.

## Consequence
Resource, clock, standing, debt, or fact change. Committed as event, never direct mutation.
