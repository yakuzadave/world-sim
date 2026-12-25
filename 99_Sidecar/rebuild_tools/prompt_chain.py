"""Prompt chain templates graph actions contracts rubric gates."""
import argparse, json, string

TEMPLATES = {
"director": "Scene {scene_packet} state {campaign_state} quest {quest}. Propose pressure faction move NPC demand. Output event proposals contract. Hidden count {hidden_count} only. Rubric story alignment.",
"mechanics": "Action {action} modifier {modifier} difficulty {difficulty}. Roll dice margin severity advantage. Output roll event branch outcome.",
"faction": "Faction {faction} standing {standing} heat {heat}. Propose move consequence standing clock deltas stated reasons.",
"npc": "NPC {npc} location {location}. Demand tell cannotLose leverage. Output demand event hidden motive count only.",
"validator": "Events {events} state {campaign_state} contracts. Check hidden leak clock reason typed deltas. Output pass repair reject reason codes one repair.",
"renderer": "Validated events {events} visible facts {visible_facts}. Render player text hidden absent no em dash.",
"summarizer": "Event log {event_log} state {campaign_state}. Summary decisions debts standing clocks discovered next pressure.",
"rubric": "Component {component} contracts. Score criteria 0 to 3 gates average accept revise reject exact fixes.",
"content": "Type {type} contract region {region} faction {faction} rubric. Draft object front matter body hidden fact draft bespoke self score.",
"subagent": "Template {template} assignment {assignment} constraints. Bounded slice numbers first no commit push.",
}
GRAPH = {
"intake": ["contract_check"], "contract_check": ["director"],
"director": ["mechanics", "faction", "npc"], "mechanics": ["validator"],
"faction": ["validator"], "npc": ["validator"],
"validator": ["renderer", "repair"], "repair": ["validator"],
"renderer": ["summarizer"], "summarizer": ["rubric"],
"rubric": ["commit", "revise"], "commit": ["next_scene"], "revise": ["director"],
}
REQUIRED = {name: [field for _, field, _, _ in string.Formatter().parse(text) if field]
            for name, text in TEMPLATES.items()}

def render(name, variables):
    missing = [v for v in REQUIRED[name] if v not in variables]
    if missing:
        return {"template": name, "missing": missing, "ok": False}
    return {"template": name, "ok": True, "prompt": TEMPLATES[name].format(**variables),
            "next": GRAPH.get(name, [])}

def chain(start="intake"):
    path = []; node = start
    while node and node not in path:
        path.append(node); nxt = GRAPH.get(node, [])
        node = nxt[0] if nxt else None
    return path

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--template", choices=list(TEMPLATES))
    ap.add_argument("--vars", default="{}"); args = ap.parse_args()
    if args.template:
        print(json.dumps(render(args.template, json.loads(args.vars)), indent=2))
    else:
        print(json.dumps({"templates": list(TEMPLATES), "graph": GRAPH, "chain": chain()}, indent=2))

if __name__ == "__main__":
    main()
