---
id: vantarum.synthesis.release_0_3_readiness
type: synthesis
name: Vantarum Release 0.3 Readiness Review and Changelog Draft
status: draft
known: true
received: 2026-12-26
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Vantarum Release 0.3 Readiness Review

Queue item 83, written 2026-12-26. Baseline is release 0.2 at local commit e50fdd6. Delta verified by git diff against that commit: 18 files changed before these notes, 1169 insertions, 72 deletions, across items 76 to 82. World-sim main is the primary head, last verified push 59b1a6e0673a9601d1fe6ec776e011bee025dc3d carrying item 82.

Verdict: ready to cut 0.3 on Dave word. No technical blocker. The open Dave decisions do not block the cut, because every undecided object is draft and export barred, so a 0.3 consumer sees the same ready corpus as 0.2 plus stronger tooling. RELEASE.md still reads 0.2 until Dave approves the cut, since this item is a readiness review with a changelog draft, not the cut itself.

## Verified state at review

- Corpus 198 objects, 193 ready, 5 draft, zero errors, zero warnings, 116 references resolved, 18 aliases, zero gap targets, zero boilerplate lines, zero one way faction conflicts.
- Empty fields census: requirements 1, the Debt Marked trait with no prerequisites, intentional.
- Schema lint zero errors across 198 objects.
- Test suite 107 passing, up from 78 at 0.2. Coverage 64 of 64 tools, lint score 100, parser gate 241 of 241 files, improvement areas list empty and derived live.
- Export: schema version 1 stamped on runtime bundle, Voyage export, and export report, generated counts total by type and by status, runtime 198, Voyage 193, barred draft or bespoke 5, draft or hidden leaks zero, schema and count drift zero, both exports sorted by stable ID.
- Route graph: 18 locations, 19 routes, total distance 39, isolated zero, unreachable zero.
- Quest branch graphs: 6 graphs, zero validation errors, seed 7 routes all six to costly_win. All six remain draft.
- Playtest evidence: live loop transcript, three seed 7 scenes committed, scene two hidden leak and reasonless heat delta rejected, repaired once, committed withheld, hidden truth absent from result, log, state, and transcript. Rubric 2.71 accept, narration 1 by design with deterministic handlers.

## Changelog draft for 0.3

### Added

- Quality improvement areas derived live, item 76: tools/quality_score.py emits one area per failing live check, contract errors, schema lint errors, below rubric accept, parser gate failures, untested tools, and empty fields past the one intentional field. Resolved areas drop off on their own. The stale hand written list is gone.
- PLAN current state refresh, item 77: corpus, tools, suite, coverage, lint, parser, release, and phase 7 queue state, with milestone 3 schema stamp and milestone 5 live model caller named as remaining proof. Note for the cut: PLAN counts have since moved to 64 tools and suite 107, so a one line refresh belongs in the cut commit.
- Build Queue space queue sync past item 18, item 78: set_queue_item upserts, items 19 to 83 backfilled, Remaining, Done, and All filters, tools/queue_sync.py parses build-queue.md into payloads with duplicate dedupe and a missing number check.
- Live loop playtest transcript, item 79: playtest-live-loop-42.md draft transcript and tools/playtest_transcript.py, validator repair proven mid loop with hidden truth asserted absent. Draft bespoke only, awaiting Dave promotion.
- Export schema version stamp, item 80: SCHEMA_VERSION 1 on both bundles and the report, generated counts, and export_diff drift alarms for missing, stale, or mismatched stamps and count drift, exiting nonzero on any alarm so batch runs fail on drift.
- Save slot lifecycle actions, item 81: rename, copy, and delete behind the slot name guard, overwrites refused, missing slots raise, same name rejected, lifecycle_payload returns the refreshed space payload with suspected facts as count only, plus CLI. No lifecycle space write was added.
- Draft promotion packet refresh, item 82: promotion-packet-43.md, five batch two drafts rubric 2.8 each and promotionReady, promote dry run clean, export impact voyage 193 to 198 and barred 5 to 0 if all five promote, six quest branch graphs validated with the graph promotion tooling gap named.

### Changed

- Export consumers gain schemaVersion and generated counts fields on both bundles. Additive only, no field removed or renamed, corpus schema unchanged since 0.2.
- export_diff now exits nonzero on drift. Any automation that treated a drift report as success will start failing, which is the point.
- Save slot files can now be renamed, copied, and deleted through the guarded helpers. Existing slot files, including slot1, are untouched.

### Migration notes draft

- No corpus schema changes and no dependency changes. tools/requirements.txt still pins PyJSONCanvas 1.0.2, python-frontmatter 1.3.0, fmql 0.4.0, and pydantic 2.14.4.
- Upgrade path: pull world-sim main, run the corpus audit, run the test suite, regenerate exports, run export_diff and confirm zero drift. Expected results are the verified state numbers above.
- Rollback path: return to the release 0.2 snapshot and regenerate exports. The new tools and the draft transcript drop out cleanly, nothing ready references them, references stay at 116 resolved either way.

## Known open lines at review

- Item 71 and item 82 decision, asked once 2026-12-26: promote the five batch two drafts, promote all eleven with quest branch graph tooling, hold, or name a subset. Not re-asked. None of the options block a 0.3 cut, the drafts stay export barred until promoted.
- Quest branch graph promotion needs tooling first: the graph validator hard requires draft status and promote.py scans markdown only. Queued as phase 8 item 85, tooling only, no promotion implied.
- Live model caller remains unproven. Deterministic handlers carry every playtest so far, handler injection is the seam. Queued as phase 8 item 86 with a recorded fake transport, no external call.
- Item 79 transcript stays draft bespoke only, awaiting Dave promotion with the other drafts.

## Phase 8 planning note

Queue review at item 83 completion: corpus clean, quality areas empty, suite and coverage full, export drift alarmed, playtest repair proven, drafts and graphs awaiting Dave, PLAN counts stale by two items, graph promotion tooling gap named, live model caller unproven, save slot lifecycle has no space write. Self improvement items 84 to 91 assigned in build-queue.md under the standing directive. Drafts never self promoted, proposals labeled, Dave decisions asked once.
