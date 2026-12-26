---
id: vantarum.synthesis.release_0_2
type: synthesis
name: Vantarum Release 0.2 Changelog and Migration Notes
status: ready
known: true
received: 2026-12-26
tags:
  - vantarum/synthesis
  - vantarum/release
---

# Vantarum Release 0.2

Changelog and migration notes for queue item 75, written 2026-12-26. Baseline is release 0.1 at local commit 046a407. Delta verified by git diff against that commit: 15 files changed before these notes, 657 insertions, 7 deletions. World-sim main is the primary head, last verified push ea16f2a92580ad3e9f089e20216cb4229114bf3c carrying items 72, 73, and 74.

## Verified state at release

- Corpus 198 objects, 193 ready, 5 draft, zero errors, zero warnings, 116 references resolved, 18 aliases, zero gap targets, zero boilerplate lines, zero one way faction conflicts.
- Empty fields census: requirements 1, the Debt Marked trait with no prerequisites, intentional.
- Schema lint zero errors across 198 objects.
- Test suite 78 passing. Coverage 62 of 62 tools, lint score 100, parser gate 241 of 241 files.
- Export: runtime bundle 198, Voyage export 193, barred draft or bespoke 5, draft or hidden leaks zero, both exports sorted by stable ID.

## Added

- Content expansion batch two, item 72: three draft items, Toll Receipt Book, Ash Sieve Gloves, Canal Hook, and two draft abilities, Count the Tolls and Work the Sluice. Bespoke only, origin claude_draft, rubric 2.8 each. They stay draft until Dave promotes them, and the Voyage export bars all five by ID.
- Agent runtime live loop, item 73: tools/live_loop.py chains scene specs through agent_runtime on committed state only, derives a seed per scene, stops on the first non commit outcome and returns the last committed state, writes a combined JSONL execution log with scene numbers, and saves or resumes state from a file. Handler injection passes through, so a live model caller can replace the deterministic default handlers without changing the loop contract. Validator repair is proven inside the loop, and hidden truth stays absent from results and logs.
- Save slot UI summaries, item 74: tools/save_slot_ui.py emits UI safe slot summaries with clocks, discovered fact IDs, suspected facts as a count only, standing, debt and event counts, and modified time. A bad slot file is reported in place without blanking the rest of the list. The Build Queue space gained a Save slots section and a set_save_slots action, and slot1 is synced there at heat 2, toxicity 0.

## Changed

- Save slot names are now guarded in tools/save_slots.py. A valid name starts with a letter or digit and then allows letters, digits, underscores, and single hyphens. Path traversal names and names with dots, spaces, or slashes raise ValueError before any file path is built.
- Four stale count assertions in tools/test_engine.py and tools/test_quality.py now expect corpus 198, draft 5, abilities 11, matching the batch two expansion.
- tools/README.md documents live_loop.py, save_slots.py, and save_slot_ui.py in the runtime section.

## Migration notes

- No corpus schema changes. No object was renamed, no field was removed, and no adopted default moved. Existing campaign state files load unchanged, and slot1 remains a valid slot name under the new guard.
- The only behavior break is the slot name guard. Any caller that saved slots under names containing dots, spaces, or path separators must rename those files to the allowed pattern before loading. No such slot exists in saves at release time, only slot1.
- New draft objects are additive and export barred. A Voyage consumer sees the same 193 ready objects as release 0.1. A runtime bundle consumer sees 198 and must keep honoring status and export flags, since the five new objects are draft and bespoke only.
- Dependencies are unchanged. tools/requirements.txt still pins PyJSONCanvas 1.0.2, python-frontmatter 1.3.0, fmql 0.4.0, and pydantic 2.14.4. No reinstall is required beyond the existing venv.
- Upgrade path: pull world-sim main, run the corpus audit, run the test suite, regenerate exports, then sync save slot summaries to the Build Queue space with the set_save_slots action. Expected results are the verified state numbers above.
- Rollback path: return to the release 0.1 snapshot and regenerate exports. The five draft objects and the two new tools drop out cleanly because nothing ready references them, references stay at 116 resolved either way.

## Known open lines at release

- Item 71, quest branch promotion for the six draft branch graphs, remains blocked on Dave call, asked 2026-12-25 and not re-asked.
- The five batch two draft objects await Dave promotion, asked 2026-12-25 and not re-asked.
- The Build Queue space queue still holds items 1 to 18 only, so items past 18 cannot be set there. Progress and log actions carry the record, and the files stay the queue of record.
