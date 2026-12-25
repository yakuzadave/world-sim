---
id: oracle_roll.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: oracle_roll
name: "<% tp.file.title %>"
status: draft
known: false
question: ""
table: ""
tableId: ""
roll_formula: "1d6"
result: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/oracle_roll
---

# <% tp.file.title %>

## Question
<% tp.frontmatter.question %>

## Oracle
- **Table:** <% tp.frontmatter.table %>
- **Formula:** `<% tp.frontmatter.roll_formula %>`
- **Roll:** 
- **Result:** 

## Interpretation
- What does this answer mean in the current scene?
- What new detail, complication, or opportunity follows?

## Follow-up
- 
