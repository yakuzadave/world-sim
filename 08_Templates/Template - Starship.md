---
id: starship.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: starship
name: "<% tp.file.title %>"
status: draft
known: false
class: ""
manufacturer: ""
crew_capacity: 0
current_crew: 0
tonnage: 0
technology_level: ""
hull: ""
shields: ""
speed: ""
armament: []
modules: []
current_location: ""
current_location_id: ""
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/starship
---

# <% tp.file.title %>

## Overview
> Brief description, visual silhouette, and first impression.

## Specifications
- **Class / Hull Type:** <% tp.frontmatter.class %>
- **Manufacturer:** <% tp.frontmatter.manufacturer %>
- **Tonnage:** <% tp.frontmatter.tonnage %>
- **Crew:** <% tp.frontmatter.current_crew %> / <% tp.frontmatter.crew_capacity %>
- **Technology Level:** <% tp.frontmatter.technology_level %>
- **Hull:** <% tp.frontmatter.hull %>
- **Shields:** <% tp.frontmatter.shields %>
- **Speed / Mobility:** <% tp.frontmatter.speed %>

## Systems & Modules
- **Power:** 
- **Propulsion:** 
- **Sensors / Communications:** 
- **Life Support:** 
- **Modules:** <% tp.frontmatter.modules %>

## Armament & Defenses
- **Weapons:** <% tp.frontmatter.armament %>
- **Defensive systems:** 
- **Weaknesses:** 

## Crew & Command
- **Captain:** 
- **Key crew:** 
- **Operating needs:** 
- **Crew tensions:** 

## Cargo & Facilities
- **Cargo / useful assets:** 
- **Facilities / special spaces:** 
- **Passengers or dependents:** 

## Role & Operations
- **Primary role:** 
- **Current mission:** 
- **Current location:** <% tp.frontmatter.current_location %>
- **Allies / affiliations:** 

## History & Hooks
- **Notable history:** 
- **Unresolved problem:** 
- **Adventure hooks:** 

## Hidden Info
> [!secret]
>
