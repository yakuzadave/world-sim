"""Tests for save slot quest state, queue item 104."""
import json
import tempfile
import unittest
from pathlib import Path

from campaign_state import apply_event, new_state
from models import CampaignState
from quest_branches import load_graphs
import quest_state
from quest_state import (advance_quest, campaign_to_slot,
                         load_quest_slot, resume_quest,
                         run_to_terminal, save_quest_slot,
                         slot_to_campaign, start_quest,
                         validate_position)
from runtime_validator import validate
from save_slot_ui import slot_summary

GRAPHS = load_graphs()
BRIBERY = GRAPHS["bribery_ledger"]


def mid_graph_state():
    state = new_state()
    state["clocks"] = {"heat": 2, "toxicity": 0}
    state = start_quest(state, BRIBERY, seed=1)
    state, record = advance_quest(state, BRIBERY)
    assert record["via"] == "failure"
    return state


class QuestStateTest(unittest.TestCase):
    def test_start_sets_position_at_start_node(self):
        state = start_quest(new_state(), BRIBERY, seed=7)
        self.assertEqual(state["activeQuest"]["nodeId"], "locker_swap")
        self.assertEqual(state["activeQuest"]["step"], 0)
        self.assertEqual(state["activeQuest"]["path"], [])
        self.assertEqual(len(state["eventLog"]), 1)

    def test_second_start_refused_while_active(self):
        state = start_quest(new_state(), BRIBERY, seed=7)
        with self.assertRaises(ValueError):
            start_quest(state, GRAPHS["forged_debts"], seed=7)

    def test_failure_advance_moves_to_setback_with_clock(self):
        state = mid_graph_state()
        self.assertEqual(state["activeQuest"]["nodeId"], "setback")
        self.assertEqual(state["activeQuest"]["path"], ["locker_swap"])
        self.assertEqual(state["clocks"]["heat"], 3)
        self.assertEqual(len(state["eventLog"]),
                         len(set(state["eventLog"])))

    def test_slot_round_trip_preserves_position(self):
        state = mid_graph_state()
        with tempfile.TemporaryDirectory() as tmp:
            save_quest_slot("mid", state, root=tmp)
            raw = json.loads((Path(tmp) / "mid.json").read_text())
            self.assertEqual(raw["activeQuest"]["nodeId"], "setback")
            loaded = load_quest_slot("mid", root=tmp)
        self.assertEqual(loaded["activeQuest"], state["activeQuest"])
        self.assertEqual(loaded["clocks"], state["clocks"])
        self.assertEqual(loaded["eventLog"], state["eventLog"])

    def test_resume_after_load_does_not_reroll(self):
        state = mid_graph_state()
        loaded = slot_to_campaign(campaign_to_slot(state))
        summary = resume_quest(loaded, BRIBERY)
        self.assertEqual(summary["nodeKind"], "conditional")
        loaded, records = run_to_terminal(loaded, BRIBERY)
        self.assertEqual([r["node"] for r in records],
                         ["setback", "costly_win"])
        self.assertIsNone(loaded["activeQuest"])
        self.assertEqual(loaded["clocks"]["heat"], 3)

    def test_resume_conditional_reads_current_facts(self):
        state = mid_graph_state()
        state["discoveredFactIds"].append("fact.kel_the_unsigned")
        state, records = run_to_terminal(state, BRIBERY)
        self.assertEqual(records[0]["next"], "escalation")
        self.assertEqual(records[-1]["node"], "escalation")

    def test_terminal_position_saves_and_clears_on_advance(self):
        state = new_state()
        state = start_quest(state, BRIBERY, seed=7)
        state, record = advance_quest(state, BRIBERY)
        self.assertEqual(record["via"], "success")
        self.assertEqual(state["activeQuest"]["nodeId"], "costly_win")
        loaded = slot_to_campaign(campaign_to_slot(state))
        self.assertEqual(resume_quest(loaded, BRIBERY)["nodeKind"],
                         "terminal")
        loaded, record = advance_quest(loaded, BRIBERY)
        self.assertEqual(record["via"], "terminal")
        self.assertIsNone(loaded["activeQuest"])

    def test_old_slot_without_active_quest_loads(self):
        legacy = {"clocks": {"heat": 2, "toxicity": 0},
                  "discoveredIds": [], "suspectedIds": [],
                  "standing": {}, "debts": [], "resources": {},
                  "triggerCooldowns": {}, "eventLog": []}
        model = CampaignState(**legacy)
        self.assertIsNone(model.activeQuest)
        self.assertIsNone(slot_to_campaign(legacy)["activeQuest"])

    def test_validator_rejects_bad_quest_delta(self):
        event = {"id": "event.test", "kind": "quest_start",
                 "deltas": [{"kind": "quest", "position": {
                     "questId": "quest.bribery_ledger",
                     "graphId": "quest_branch.forged_debts",
                     "nodeId": "setback", "seed": 1, "step": 3,
                     "path": []}}],
                 "narration": "x", "visibleFactIds": [],
                 "hiddenFactIds": []}
        result = validate(event, new_state())
        self.assertFalse(result["valid"])
        codes = {e["code"] for e in result["errors"]}
        self.assertIn("quest_pair_mismatch", codes)
        self.assertIn("quest_step_invalid", codes)
        state, result = apply_event(new_state(), event)
        self.assertIsNone(state["activeQuest"])

    def test_validate_position_against_graph(self):
        position = {"questId": "quest.bribery_ledger",
                    "graphId": "quest_branch.bribery_ledger",
                    "nodeId": "nowhere", "seed": 1, "step": 1,
                    "path": ["locker_swap"]}
        errors = validate_position(position, BRIBERY)
        self.assertTrue(any("not in graph" in e for e in errors))
        self.assertEqual(validate_position(None), [])

    def test_advance_without_active_quest_raises(self):
        with self.assertRaises(ValueError):
            advance_quest(new_state(), BRIBERY)
        with self.assertRaises(ValueError):
            resume_quest(new_state(), BRIBERY)

    def test_slot_summary_carries_active_quest(self):
        state = mid_graph_state()
        with tempfile.TemporaryDirectory() as tmp:
            save_quest_slot("mid", state, root=tmp)
            summary = slot_summary("mid", root=tmp)
        self.assertEqual(summary["activeQuest"]["nodeId"], "setback")
        self.assertEqual(summary["suspectedCount"], 0)

    def test_every_graph_runs_start_to_terminal(self):
        for name, graph in GRAPHS.items():
            with self.subTest(graph=name):
                state = start_quest(new_state(), graph, seed=7)
                state, records = run_to_terminal(state, graph)
                self.assertIsNone(state["activeQuest"])
                self.assertEqual(records[-1]["via"], "terminal")
                self.assertEqual(len(state["eventLog"]),
                                 len(set(state["eventLog"])))


if __name__ == "__main__":
    unittest.main()
