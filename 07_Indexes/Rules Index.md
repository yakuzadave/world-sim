---
export:
  bespoke: false
  voyage: false
id: index.rules
known: true
name: Rules Index
status: ready
tags:
- vantarum/index
type: index
---

# Rules Index

```dataview
TABLE type, attribute, skillType, status
FROM "01_Rules"
WHERE contains(["resource", "attribute", "skill", "ability", "trigger"], type)
SORT type ASC, name ASC
```
