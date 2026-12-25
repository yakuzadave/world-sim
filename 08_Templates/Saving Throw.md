---
id: saving_throw.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: saving_throw
name: "<% tp.file.title %>"
status: draft
character: ""
ability: ""
difficulty: 10
modifier: 0
roll_formula: "1d20"
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/saving_throw
---

# <% tp.file.title %>

## Save Details
- **Character:** <% tp.frontmatter.character %>
- **Ability / Defense:** <% tp.frontmatter.ability %>
- **Difficulty:** <% tp.frontmatter.difficulty %>
- **Modifier:** <% tp.frontmatter.modifier %>

## Roll
- **Formula:** `<% tp.frontmatter.roll_formula %> + <% tp.frontmatter.modifier %>`
- **Result:** 

## Outcome
- **Success / Failure:** 
- **Effect on success:** 
- **Effect on failure:** 

## Notes
- 
