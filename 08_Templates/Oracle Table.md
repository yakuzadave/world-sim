---
id: oracle_table.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: oracle_table
name: "<% tp.file.title %>"
status: draft
known: true
question: ""
roll_formula: "1d6"
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/oracle_table
---

# <% tp.file.title %>

## Oracle Question
<% tp.frontmatter.question %>

## Roll
- **Formula:** `<% tp.frontmatter.roll_formula %>`
- **Result:** 

## Results
| Roll | Outcome |
| --- | --- |
| 1 |  |
| 2 |  |
| 3 |  |
| 4 |  |
| 5 |  |
| 6 |  |

## Interpretation
- 

## Hidden Info
> [!secret]
>
