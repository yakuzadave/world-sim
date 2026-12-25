---
id: ship_engagement.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: ship_engagement
name: "<% tp.file.title %>"
status: draft
known: false
location: ""
location_id: ""
attacker: ""
defender: ""
objective: ""
range_band: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: true
  bespoke: true
tags:
  - vantarum/ship_engagement
---

# <% tp.file.title %>

## Engagement Brief
- **Location:** <% tp.frontmatter.location %>
- **Attacker:** <% tp.frontmatter.attacker %>
- **Defender:** <% tp.frontmatter.defender %>
- **Objective:** <% tp.frontmatter.objective %>
- **Starting range / position:** <% tp.frontmatter.range_band %>

## Battlefield
- **Hazards / terrain:** 
- **Visibility / sensor conditions:** 
- **Escape routes:** 
- **Third parties:** 

## Combatants
| Ship / force | Hull | Shields | Morale | Notes |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |

## Round Log
| Round | Maneuver / action | Damage or change | Result |
| --- | --- | --- | --- |
| 1 |  |  |  |

## Critical Events
- **Systems disabled:** 
- **Crew / command consequences:** 
- **Turning point:** 

## Outcome & Fallout
- **Winner / objective result:** 
- **Losses:** 
- **Debts, reprisals, or new leads:** 

## Hidden Info
> [!secret]
>
