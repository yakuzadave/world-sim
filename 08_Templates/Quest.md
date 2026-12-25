---
id: quest.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: quest
name: "<% tp.file.title %>"
status: draft
known: false
client: ""
clientId: ""
pressure: ""
location: ""
locationId: ""
obstacle: ""
factions: []
factionIds: []
noncombatRoute: ""
consequence: ""
reward: ""
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/quest
---

# <% tp.file.title %>
## Brief
Concrete client or pressure. No predetermined destiny.

## Obstacle
Practical problem at the location, not abstract difficulty.

## Conflicting Interests
At least two factions or NPCs who want different outcomes.

## Noncombat Route
-

## Consequence
What changes in reputation, territory, resources, access, or relationships.

## Hidden Info
> [!secret]
>
