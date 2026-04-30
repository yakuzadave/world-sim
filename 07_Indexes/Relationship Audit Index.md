---
export:
  bespoke: false
  voyage: false
id: index.relationship_audit
known: true
name: Relationship Audit Index
status: ready
tags:
  - vantarum/index
  - vantarum/relationships
type: index
---

# Relationship Audit Index

```dataview
TABLE type, region, regionId, realm, realmId, factions, factionIds, baseLocation, baseLocationId
FROM "02_World" OR "03_Factions" OR "04_Characters" OR "06_Campaigns"
WHERE type = "location" OR type = "region" OR type = "faction" OR region OR regionId OR realm OR realmId OR factions OR factionIds OR baseLocation OR baseLocationId
SORT type ASC, name ASC
```