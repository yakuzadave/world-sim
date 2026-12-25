---
id: debt.<% tp.file.title.toLowerCase().replaceAll(" ", "_").replaceAll("-", "_") %>
type: debt
name: "<% tp.file.title %>"
status: draft
known: false
creditor: ""
creditorId: ""
debtor: ""
debtorId: ""
amountScrip: 0
favor: ""
dueCondition: ""
collateral: ""
statusNote: open
hiddenInfo: ""
created: '<% tp.date.now("YYYY-MM-DD") %>'
updated: '<% tp.date.now("YYYY-MM-DD") %>'
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/debt
---

# <% tp.file.title %>
## Terms
What was borrowed, what repayment looks like, who witnessed it.

## Collection
How the creditor collects, and what refusal costs.

## Hidden Info
> [!secret]
> Forged, duplicated, or load-bearing. Say which.
