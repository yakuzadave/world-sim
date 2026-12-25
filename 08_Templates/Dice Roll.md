---
id: dice_roll.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: dice_roll
name: "<% tp.file.title %>"
status: draft
known: false
purpose: ""
roll_formula: "1d20"
modifier: 0
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/dice_roll
---

# <% tp.file.title %>

## Roll Context
- **Purpose:** <% tp.frontmatter.purpose %>
- **Formula:** `<% tp.frontmatter.roll_formula %> + <% tp.frontmatter.modifier %>`
- **Modifier:** <% tp.frontmatter.modifier %>
- **Result:** 

## Outcome
- **What happened?** 
- **Consequences:** 

## Notes
- 
