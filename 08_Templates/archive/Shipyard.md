---
id: shipyard.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: shipyard
name: "<% tp.file.title %>"
status: draft
known: false
location: ""
location_id: ""
operator: ""
capacity: ""
services: []
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/shipyard
---

# <% tp.file.title %>

## Yard Profile
- **Location:** <% tp.frontmatter.location %>
- **Operator:** <% tp.frontmatter.operator %>
- **Capacity:** <% tp.frontmatter.capacity %>
- **Services:** <% tp.frontmatter.services %>

## What Can Be Done Here
- **Repairs:** 
- **Refit / upgrade:** 
- **New construction:** 
- **Typical turnaround:** 

## Access & Cost
- **Who gets priority:** 
- **Payment accepted:** 
- **Permits / restrictions:** 
- **What is hard to acquire:** 

## People & Problems
- **Yardmaster / key contact:** 
- **Current bottleneck:** 
- **Complication or opportunity:** 

## Hidden Info
> [!secret]
>
