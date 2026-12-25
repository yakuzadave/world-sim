---
id: initiative.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: initiative
name: "<% tp.file.title %>"
status: draft
combat: ""
combatId: ""
participant: ""
modifier: 0
roll_formula: "1d20"
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/initiative
---

# <% tp.file.title %>

## Initiative Roll
- **Combat:** <% tp.frontmatter.combat %>
- **Participant:** <% tp.frontmatter.participant %>
- **Modifier:** <% tp.frontmatter.modifier %>
- **Formula:** `<% tp.frontmatter.roll_formula %> + <% tp.frontmatter.modifier %>`
- **Result:** 

## Turn Order
1. 
2. 
3. 
4. 

## Round Notes
- 
