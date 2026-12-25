---
id: trigger.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: trigger
name: "<% tp.file.title %>"
status: draft
known: false
conditions: []
effects: []
script: ""
recurring: true
cooldownScenes: 1
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/trigger
---

# <% tp.file.title %>
## Conditions
- Fictional, state, or schedule. Say which kind each condition is.

## Effects
-

## Referee Notes
Create a choice, not a punishment spiral. Name the exits.

## Hidden Info
> [!secret]
>
