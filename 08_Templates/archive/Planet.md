---
id: planet.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: planet
name: "<% tp.file.title %>"
status: draft
known: false
system: ""
systemId: ""
climate: ""
size: ""
gravity: ""
terrain: []
resources: []
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/planet
---

# <% tp.file.title %>

## Overview
> Brief planetary description.

## Physical Characteristics
- **Size:** 
- **Gravity:** 
- **Climate:** 
- **Terrain Types:** 

## Resources
- 

## Points of Interest
- 

## Factions Present
- 

## Hidden Info
> [!secret]
>
