---
id: trade_route.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: trade_route
name: "<% tp.file.title %>"
status: draft
known: false
origin: ""
origin_id: ""
destination: ""
destination_id: ""
travel_time: ""
risk: ""
traffic: ""
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/trade_route
---

# <% tp.file.title %>

## Route Summary
- **Origin:** <% tp.frontmatter.origin %>
- **Destination:** <% tp.frontmatter.destination %>
- **Typical travel time:** <% tp.frontmatter.travel_time %>
- **Traffic:** <% tp.frontmatter.traffic %>
- **Risk:** <% tp.frontmatter.risk %>

## Stops & Waypoints
1. **Waypoint:** 
   - Service / reason to stop: 
   - Complication: 

## Commerce
- **Common cargo:** 
- **Scarce / valuable goods:** 
- **Major carriers or brokers:** 
- **Fees, tariffs, or customs:** 

## Route Hazards
- **Environmental / navigational:** 
- **Political / security:** 
- **Known trouble spot:** 

## Travel Events
- **Routine event:** 
- **Unexpected opportunity:** 
- **Escalating danger:** 

## Hidden Info
> [!secret]
>
