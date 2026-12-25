---
id: route.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: route
name: "<% tp.file.title %>"
status: draft
known: true
from: ""
fromId: ""
to: ""
toId: ""
distance: 2
owner: ""
ownerId: ""
toll: ""
hazard: ""
pressureClock: heat
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/route
---

# <% tp.file.title %>
## Description
How people actually travel this route, and who watches it.

## Toll
What passage costs. Scrip is the exception, favors and filters are normal.

## Hazard
What goes wrong here, and which clock it moves.

## Hidden Info
> [!secret]
>
