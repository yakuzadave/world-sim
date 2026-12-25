---
id: star_system.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: star_system
name: "<% tp.file.title %>"
status: draft
known: false
star_type: ""
num_planets: 0
habitable_planets: []
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/star_system
---

# <% tp.file.title %>

## Overview
> Brief description of the system.

## Stellar Details
- **Star Type:** 
- **Number of Planets:** 
- **Habitable Planets:** 

## Notable Planets
- 

## Factions Present
- 

## Hidden Info
> [!secret]
>
