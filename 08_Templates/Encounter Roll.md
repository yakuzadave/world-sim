---
id: encounter_roll.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: encounter_roll
name: "<% tp.file.title %>"
status: draft
location: ""
locationId: ""
encounter_table: ""
encounter_table_id: ""
roll_formula: "1d6"
threat_level: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/encounter_roll
---

# <% tp.file.title %>

## Encounter Context
- **Location:** <% tp.frontmatter.location %>
- **Encounter Table:** <% tp.frontmatter.encounter_table %>
- **Threat Level:** <% tp.frontmatter.threat_level %>

## Roll
- **Formula:** `<% tp.frontmatter.roll_formula %>`
- **Result:** 
- **Encounter:** 

## Scene Setup
- **Immediate situation:** 
- **What changes if the crew engages or avoids it?** 

## Hidden Info
> [!secret]
>
