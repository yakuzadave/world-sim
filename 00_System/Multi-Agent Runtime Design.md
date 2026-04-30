---
id: system.multi_agent_runtime_design
type: config
name: Multi-Agent Runtime Design
status: ready
known: true
export:
  voyage: false
  bespoke: true
tags:
  - vantarum/config
  - vantarum/agent
---

# Multi-Agent Runtime Design

The vault is the canonical authoring layer. The Python sidecar is the validator, compiler, migration tool, and runtime adapter.

The runtime bundle is the agent input: stable IDs, typed metadata, Markdown bodies, relative paths, export flags, and outbound links.

## Event-Sourced Campaign State

Campaign state should move through committed events, not direct freeform mutation.

LLM agents propose events.
Python validates events.
Only validated events are committed.

## Agent Roles

### Director Agent

Maintains scene pressure, pacing, spotlight, and consequence framing.

### Mechanics Agent

Maps fictional action to resources, skills, abilities, triggers, and clocks.

### Faction Agent

Tracks faction goals, conflicts, exposure, and retaliation.

### NPC Agent

Renders NPC motives, tells, offers, and breaking points without revealing undiscovered secrets.

### Validator Agent

Checks proposed events against sidecar rules, stable IDs, and campaign state.

### Renderer Agent

Turns validated state into player-facing prose, handouts, and summaries.

### Summarizer Agent

Condenses sessions into durable campaign notes, discovered IDs, unresolved hooks, and next pressures.

## Runtime Rule

Agents can suggest. Python decides what becomes state.