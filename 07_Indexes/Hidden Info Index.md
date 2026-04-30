---
export:
  bespoke: false
  voyage: false
id: index.hidden_info
known: false
name: Hidden Info Index
status: ready
tags:
- vantarum/index
- gm/secret
type: index
---

# Hidden Info Index

```dataview
TABLE type, hiddenInfo
FROM "02_World" OR "03_Factions" OR "04_Characters/NPCs"
WHERE hiddenInfo != ""
SORT type ASC, name ASC
```
