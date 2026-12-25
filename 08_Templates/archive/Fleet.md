---
id: fleet.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: fleet
name: "<% tp.file.title %>"
status: draft
known: false
faction: ""
faction_id: ""
commander: ""
strength: ""
readiness: ""
ships: []
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/fleet
---

# <% tp.file.title %>

## Fleet Overview
> Identity, reputation, and strategic purpose.

## Order of Battle
- **Flagship:** 
- **Heavy ships:** 
- **Escorts / patrol craft:** 
- **Support vessels:** 
- **Strength:** <% tp.frontmatter.strength %>

## Command
- **Faction:** <% tp.frontmatter.faction %>
- **Commander:** <% tp.frontmatter.commander %>
- **Doctrine:** 
- **Readiness:** <% tp.frontmatter.readiness %>

## Strategic Situation
- **Current objective:** 
- **Operating area:** 
- **Supply situation:** 
- **Allies / rivals:** 

## Tactics & Signature
- **Preferred engagement range:** 
- **Opening move:** 
- **Known weakness:** 

## Hidden Info
> [!secret]
>
