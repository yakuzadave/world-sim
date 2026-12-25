---
id: ship_module.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: ship_module
name: "<% tp.file.title %>"
status: draft
known: false
module_type: ""
manufacturer: ""
power_draw: ""
crew_required: 0
compatible_classes: []
installed_on: ""
installed_on_id: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/ship_module
---

# <% tp.file.title %>

## Overview
> What the module looks like and what it does.

## Specifications
- **Type:** <% tp.frontmatter.module_type %>
- **Manufacturer:** <% tp.frontmatter.manufacturer %>
- **Power Draw:** <% tp.frontmatter.power_draw %>
- **Crew Required:** <% tp.frontmatter.crew_required %>
- **Compatible Classes:** <% tp.frontmatter.compatible_classes %>
- **Installed On:** <% tp.frontmatter.installed_on %>

## Capabilities
- 

## Limits & Costs
- **Trade-offs:** 
- **Maintenance:** 
- **Failure signs:** 

## History & Hooks
- 

## Hidden Info
> [!secret]
>
