---
id: vantarum.synthesis.release_0_4
type: synthesis
name: Release 0.4 Readiness Review
status: draft
known: true
origin: claude_draft
export:
  voyage: false
  bespoke: true
received: 2026-12-28
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Release 0.4 Readiness Review

Draft bespoke only, origin claude_draft. Readiness review and changelog draft against release 0.3, cut 2026-12-27 at local commit e51b707. The cut stays Dave call. RELEASE.md still reads 0.3 until Dave approves.

## Verdict

Ready to cut on Dave word. No technical blocker. Open Dave decisions do not block: the one draft quest graph and three draft transcripts stay export barred, and the terminal effects proposal and clean_win fix are proposals, not shipped behavior.

## Delta since 0.3

24 files changed, 2768 insertions, 24 deletions, items 90 to 98 plus push records.

- Item 90: quest branch playtest transcript, playtest-quest-branch-45.md draft, tools/playtest_transcript_two.py. Bribery ledger seed 7 to costly_win, leak repair proven, rubric 2.75.
- Item 92: PLAN current state refresh post 0.3.
- Item 93: seventh quest branch graph, the_unweighed_ash.json draft bespoke only. Export questBranches runtime 7, voyage 6, barred 1.
- Item 94: branch route diversity sweep, tools/branch_sweep.py, branch-route-sweep-46.md draft. Finding: clean_win unreachable in forged_debts and privilege_bypass, fix proposal awaiting Dave.
- Item 95: router events into live loop, tools/router_loop.py. All seven graphs commit at seed 7, zero repairs, final clocks match router.
- Item 96: recorded transport playtest, tools/playtest_recorded_transport.py, playtest-recorded-transport-47.md draft. Narration 2 capped, rubric 2.88, zero external calls.
- Item 97: branch terminal state effects proposal, branch-terminal-effects-48.md draft, tools/terminal_effects.py. 21 terminals, dry run 21 of 21 committed, graph files untouched, awaiting Dave approval.
- Item 98: quest branch canvas, Vantarum Quest Branches.canvas, 43 nodes, 42 edges, zero orphans, tools/make_quest_branches_canvas.py.

## Verified numbers, 2026-12-28

- Corpus 203 objects, 203 ready, 0 draft objects, audit 0 errors, 0 warnings, 118 references, 0 gap targets, boilerplate 0, one-way conflicts 0.
- Schema lint 0 errors. Empty census requirements 1, intentional.
- Suite 186 passing, coverage 72 of 72 tools, quality score 100, parser 246 of 246, improvement areas empty.
- Export schema version 2, runtime 203, voyage 203, questBranches runtime 7 voyage 6 barred 1, export_diff ok true, zero leaks, zero drift.
- Route graph total distance 39, isolated zero per item 98 verification.
- World-sim main 42abfe7729e1173b12790143120fe27b5052f421 carries items 90 to 98, pushed 2026-12-28. Unpushed increments since that push: zero before this item.

## Migration notes draft

No schema version change, still version 2. No dependency changes. New tools are additive: branch_sweep, router_loop, playtest_transcript_two, playtest_recorded_transport, terminal_effects, make_quest_branches_canvas. One new draft graph file joins the runtime bundle and stays barred from Voyage export until Dave promotes it. Rollback: return to the 0.3 snapshot and regenerate exports, export_diff zero drift.

## Open decisions carried, not blockers

- Promote or hold: transcripts 42, 45, and 47, and the Unweighed Ash branch graph. Asked once each, not re-asked.
- Terminal effects shape and values, clock relief clamp at zero recommended. Asked once at item 97.
- Clean_win fix, modifier 3 or difficulty 12 for forged_debts and privilege_bypass. Asked once at item 94.
- Release 0.4 cut itself. This review asks once.

## Phase 10 queue appended

Phase 9 exhausted at item 99. Planning session under standing directive appended items 100 to 107 in build-queue.md: PLAN refresh, multi quest session chain, terminal effects canvas, content batch four, save slot quest state, human play packet, branch sweep armed clock starts, release 0.4 cut execution. Blocked-on-Dave work stays out of the open queue until Dave answers.
