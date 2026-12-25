---
id: starship_crew.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: starship_crew
name: "<% tp.file.title %>"
status: draft
known: false
role: ""
ship: ""
ship_id: ""
faction: ""
faction_id: ""
species: ""
loyalty: ""
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/starship_crew
---

# <% tp.file.title %>

## Crew Profile
- **Role:** <% tp.frontmatter.role %>
- **Ship:** <% tp.frontmatter.ship %>
- **Faction:** <% tp.frontmatter.faction %>
- **Species:** <% tp.frontmatter.species %>
- **Loyalty:** <% tp.frontmatter.loyalty %>

## At the Table
- **Look / manner:** 
- **Voice:** 
- **Signature behavior:** 

## Personality & Motivations
- **Wants:** 
- **Fears:** 
- **Keepsake / personal detail:** 

## Duties & Expertise
- **What they handle aboard ship:** 
- **Strength:** 
- **Pressure point:** 

## Relationships
- **Crew ties:** 
- **Tension or secret:** 

## Hidden Info
> [!secret]
>
