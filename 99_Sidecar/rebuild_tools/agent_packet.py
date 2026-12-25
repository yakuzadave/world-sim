"""Agent packet generator prompt chain roles."""
import json
from prompt_chain import TEMPLATES, GRAPH

ROLES = ["director","mechanics","faction","npc","validator","renderer","summarizer"]

def packets(scene="toll gate", state="heat 2", quest="bribery ledger"):
    base = {"scene_packet": scene, "campaign_state": state, "quest": quest,
            "hidden_count": 1, "action": "negotiate", "modifier": 5, "difficulty": 12,
            "faction": "municipal enclosure", "standing": 0, "heat": 2,
            "npc": "kel", "location": "toll gate", "events": "[]",
            "visible_facts": "queue", "event_log": "[]"}
    from prompt_chain import render
    return {role: render(role, base) for role in ROLES}

if __name__ == "__main__":
    print(json.dumps(packets(), indent=2))
