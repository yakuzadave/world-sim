---
id: npc.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: npc
name: "<% tp.file.title %>"
status: draft
known: false
role: ""
faction: ""
factionId: ""
location: ""
locationId: ""
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/npc
---

# <% tp.file.title %>

## Description
> [!info] Brief description

## Personality
- 

## Goals
- 

## At The Table
- Role: <% tp.frontmatter.role %>
- Faction: <% tp.frontmatter.faction %>
- Location: <% tp.frontmatter.location %>

## Secrets
> [!secret]
>
