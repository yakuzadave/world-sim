---
id: vantarum.prompt_chains
type: plan
name: Vantarum Prompt Chain Templates
status: ready
known: true
updated: 2026-12-25
tags:
  - vantarum/plan
  - vantarum/prompt-chains
---

# Vantarum Prompt Chain Templates

Dave direction 2026-12-25. LangChain style prompt templates, graph prompt chain actions, data contracts CONTRACTS.md, rubric RUBRIC.md, breadcrumbs AGENTS.md PLAN.md SUBAGENT_PROMPTS.md.

## Template format

Variables in braces, input contract, output contract, rubric criteria, tools allowed, next nodes conditional branches. Example variables scene_packet, campaign_state, quest, faction, npc, dice_result, hidden_count.

## Chain graph

Intake node, contract check node, director node, mechanics dice node, faction move node, NPC demand node, validator node, repair node one attempt, renderer visible only node, summarizer node, rubric score node, commit event node, next scene conditional clock fact standing resource.

Branches strong success success failure, validator pass repair reject, rubric accept revise reject, heat toxicity thresholds, fact discovered, standing change.

## Prompt templates

Director: Given scene_packet campaign_state quest, propose scene pressure faction move NPC demand, output event proposals contract, hidden count only, rubric story alignment.

Mechanics: Given action attributes skill difficulty, roll vantarum_dice, margin severity advantage, output roll event, branch outcome.

Faction: Given faction wants sells escalation standing heat, propose move consequence, output standing clock deltas stated reasons.

NPC: Given npc demand tell cannotLose location, propose dialogue action leverage, output demand event, hidden motive count only.

Validator: Given event proposals campaign_state contracts, check hidden leak clock reason typed deltas, output pass repair reject reason codes, one repair attempt.

Renderer: Given validated events visible facts scene_packet, render player text, hidden facts absent, names resident speech, no em dash.

Summarizer: Given event log campaign_state, summary decisions debts standing clocks discovered facts, next pressure.

Rubric: Given component story item contracts, score criteria 0 to 3 gates average, accept revise reject, exact fixes.

Content generator: Given type contract region faction rubric, draft object front matter body hidden fact, draft bespoke origin claude_draft, self score.

Subagent task: Given template assignment constraints, bounded slice report numbers first, no commit push, orchestrator integrates.

## Python implementation

tools/prompt_chain.py template registry render variables graph nodes edges conditional routing rubric gate contract check. tools/agent_runtime.py runs the graph as a deterministic loop with injectable node handlers, one repair attempt after validator rejection, one revise loop after rubric revise, and a JSONL execution log carrying prompt hashes and hidden fact counts only, never hidden text. Tools story_router dice branches, orchestrator subagent prompts, rubric_scorer, contract_validator.
