---
id: vantarum.synthesis.schema_conventions_33
type: synthesis
name: Vantarum Schema Conventions
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/schema
---

# Vantarum Schema Conventions

Queue item 18, proposal for Dave approval.

| Type | Name field | Relationship style | Notes |
| - | - | - | - |
| ability | human name | prerequisites costs conditions ID lists | effectKind timing target required |
| attribute | machine key, displayName human | modifiesResource wiki plus ID | shortName unique |
| resource | human name | contributors derived from attributes | class character or pressure |
| skill | human name | attribute machine key plus attributeId | startingItems retire or grant, decision open |
| trigger | human name | script allowlist functions | recurring needs cooldown |
| region | human name | factions wiki plus factionIds parallel | imageUrl retire if unused |
| location | human name | region wiki plus regionId, factions parallel | areas populate or retire |
| route | human name | fromId toId ownerId | toll hazard pressureClock |
| faction | human name | baseLocation and leader wiki plus ID, conflicts parallel | wants sells escalation |
| npc | human name | faction and location wiki plus ID | demand tell cannotLose |
| item | human name | factionId optional | cost effects itemType rarity |
| trait | human name | requirements ID list | category effects |
| quest | human name | clientId locationId factionIds | recipe gate |
| archetype | human name | startingSkillId traitId itemIds | pointBuy 8 |
| table | human name | regionId factionId | six rows |
| template | title generated | camelCase ID fields | draft voyage false |

Empty field cleanup proposal: areas populate per location or retire field, startingItems grant Medicae patches and Chem Resilience filters or retire, imageUrl retire until art exists, damage fields on non weapons retire.

Validator should enforce one convention per type, parallel array lengths, link and ID agreement.
