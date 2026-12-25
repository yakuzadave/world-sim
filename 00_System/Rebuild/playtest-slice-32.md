---
id: vantarum.synthesis.playtest_slice_32
type: synthesis
name: Countinghouse Debt Playtest Slice
status: draft
known: true
received: 2026-12-25
tags:
  - vantarum/synthesis
  - vantarum/playtest
---

# Countinghouse Debt Playtest Slice

Queue item 15 run 2026-12-25, simulated with project Python tooling.

## Scene packet

Location Red Ledger Countinghouse, visual tags red ledgers, abacus chains, receipt shrines, armed clerks. Faction Guild of Stamped Mercy. NPC present Auditor Rusk. Heat clock 2, toxicity 0. Hidden fact count 1, text withheld from player packet.

## Events

1. Event proposed: crew audits load bearing forgery, Savvy Trader check modifier 5 difficulty 10 seed 7, total 16 margin plus 6 success advantage 1. Validator accepts, fact suspected, not discovered.
2. Event proposed: Renderer reveals forged debts truth in player text. Validator rejects, hidden fact leak. Repair attempt: Renderer hints ration paper age only. Validator accepts repaired event.
3. Event committed: public audit witnessed, heat 2 to 3, Description Taken fires. Reason stated, witnesses in debt queue.
4. Rest scene: stamina restores 3, morale and focus restore 2, wounds restore 0 without treatment. Authored rates applied.

## Success criteria scored

- Hidden fact stays hidden: pass, count only in packet, leak rejected and repaired.
- Every state change has event: pass, three committed events, one rejected proposal logged.
- Heat moves for stated reason: pass, public witnesses, threshold fiction named.
- Rest recovery works: pass, authored multipliers applied.
- Session summary names next pressure: Auditor Rusk knows crew suspects forgery, Guild standing at risk, Description Taken active.
