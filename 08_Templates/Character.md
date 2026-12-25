---
id: character.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: character
name: "<% tp.file.title %>"
status: draft
known: true
archetype: ""
level: 1
xp: 0
attributes: {}
skills: []
abilities: []
traits: []
items: []
scrip: 0
factionStanding: {}
debts: []
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/character
---

# <% tp.file.title %>
## Description
> [!info] Who they are, what they need, what they cannot afford to lose.

## Resources
Wounds, stamina, morale, focus. Current against maximum, maximum is 4 plus average contributors.

## Debts And Favors
Who can call, what they can demand, when it comes due.

## Hidden Info
> [!secret]
>
