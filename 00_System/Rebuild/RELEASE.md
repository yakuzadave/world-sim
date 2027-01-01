---
id: vantarum.release_0_4
type: plan
name: Vantarum Story Engine Release 0.4
status: ready
known: true
updated: 2026-12-31
tags:
  - vantarum/release
---

# Vantarum Story Engine 0.4

Cut 2026-12-31 on Dave approval, with the pending promotions approved the same day. Corpus 243 ready, zero draft, audit zero errors, 134 references. Export schema version 2, runtime 243, Voyage 243, quest branches 14 and 14, barred 0, zero leaks, zero drift. Suite 346 passing, coverage 82 of 82, quality 100, parser 286 of 286.

Since 0.3: quest branch graphs for every quest except The Second Soft Glove, branch route and chain diversity sweeps, router events into the live loop, recorded transport playtest, terminal effects proposal behind a preview flag, quest chain save resume, human play packets, content batches four through eleven, save slot portable bundles with CLI audit, and all pending draft objects, graphs, packets, transcript, and reports promoted by Dave. Terminal effects shape and values were not part of the promotion approval and stay a proposal, effects land nowhere until Dave approves item 97.

Migration: pull world-sim main, audit, test suite, regenerate exports, export_diff zero drift. Schema version 2 unchanged. Save slots gain additive activeQuest and chain fields, old slots load with null. Portable save slot bundles are additive at schema version 1. Rollback return to the 0.3 snapshot and regenerate exports.

Full changelog: release-0-4-49.md. World-sim main primary head.
