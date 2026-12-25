---
id: campaign.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: campaign
name: "<% tp.file.title %>"
status: draft
known: true
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
tags:
  - vantarum/campaign
export:
  voyage: false
  bespoke: true
---

# <% tp.file.title %>

## Overview
> Brief description of the campaign.

## Current Focus
- 

## Discovered Secrets
- 

## Regions
- 

## Factions Involved
- 

## Clocks
```yaml
# Define campaign clocks here
```
