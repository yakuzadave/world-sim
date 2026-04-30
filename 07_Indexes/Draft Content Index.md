---
export:
  bespoke: false
  voyage: false
id: index.draft_content
known: true
name: Draft Content Index
status: ready
tags:
  - vantarum/index
type: index
---

# Draft Content Index

```dataview
TABLE type, status, export.voyage, export.bespoke, tags
FROM ""
WHERE status = "draft"
SORT type ASC, name ASC
```