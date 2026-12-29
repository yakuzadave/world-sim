"""Tests for quest chain save resume, queue item 112."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain_state import (advance_chain, chain_status, load_chain_slot,
                               main, run_chain, save_chain_slot,
                               start_chain)
from quest_state import campaign_to_slot, slot_to_campaign, start_quest
from runtime_validator import validate

GRAPHS = load_graphs()
BY_ID = {g["id"]: g for g in GRAPHS.values()}


def steps(*pairs):
    return [{"graph": GRAPHS[name], "seed": seed}
            for name, seed in pairs]


def heat_state(heat=1):
    state = new_state()
    state["clocks"] = {"heat": heat, "toxicity": 0}
    return state


class QuestChainStateTest(unittest.TestCase):
    def test_plan_rides_in_position(self):
        state = start_chain(heat_state(), steps(
            ("bribery_ledger", 1), ("privilege_bypass", 1)))
        position = state["activeQuest"]
        self.assertEqual(position["chainIndex"], 0)
        self.assertEqual(
            [e["questId"] for e in position["chainPlan"]],
            ["quest.bribery_ledger", "quest.privilege_bypass"])
        self.assertTrue(state["eventLog"][0].endswith(".chain1"))

    def test_resume_mid_first_quest_without_reroll(self):
        state = start_chain(heat_state(), steps(
            ("bribery_ledger", 1), ("privilege_bypass", 1)))
        state, first = advance_chain(state, BY_ID)
        self.assertEqual(first["via"], "failure")
        self.assertEqual(state["activeQuest"]["nodeId"], "setback")
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", state, root=tmp)
            loaded = load_chain_slot("chain", BY_ID, root=tmp)
        self.assertEqual(loaded["activeQuest"], state["activeQuest"])
        status = chain_status(loaded, BY_ID)
        self.assertEqual(status["nodeKind"], "conditional")
        self.assertEqual(status["chainIndex"], 0)
        self.assertEqual(len(status["chainRemaining"]), 1)
        loaded, records = run_chain(loaded, BY_ID)
        nodes = [r["node"] for r in records]
        self.assertEqual(nodes, ["setback", "costly_win",
                                 "walk_service_crawl", "setback",
                                 "escalation"])
        self.assertEqual(loaded["clocks"]["heat"], 3)
        self.assertIsNone(loaded["activeQuest"])
        self.assertTrue(records[-1]["chainComplete"])
        self.assertEqual(len(loaded["eventLog"]),
                         len(set(loaded["eventLog"])))

    def test_boundary_opens_next_quest_in_same_call(self):
        state = start_chain(heat_state(), steps(
            ("bribery_ledger", 7), ("managed_water", 7)))
        state, _ = advance_chain(state, BY_ID)
        state, record = advance_chain(state, BY_ID)
        self.assertEqual(record["node"], "costly_win")
        self.assertEqual(record["startedNext"]["questId"],
                         "quest.managed_water")
        self.assertEqual(state["activeQuest"]["chainIndex"], 1)
        self.assertEqual(state["activeQuest"]["step"], 0)
        self.assertTrue(state["eventLog"][-1].endswith(".chain2"))

    def test_save_at_terminal_and_at_next_start_resume_same(self):
        base = start_chain(heat_state(), steps(
            ("bribery_ledger", 1), ("privilege_bypass", 1)))
        base, _ = advance_chain(base, BY_ID)
        base, _ = advance_chain(base, BY_ID)
        self.assertEqual(base["activeQuest"]["nodeId"], "costly_win")
        at_terminal = slot_to_campaign(campaign_to_slot(base))
        crossed, _ = advance_chain(base, BY_ID)
        at_start = slot_to_campaign(campaign_to_slot(crossed))
        self.assertEqual(at_start["activeQuest"]["chainIndex"], 1)
        end_a, _ = run_chain(at_terminal, BY_ID)
        end_b, _ = run_chain(at_start, BY_ID)
        self.assertEqual(end_a["clocks"], end_b["clocks"])
        self.assertEqual(end_a["eventLog"], end_b["eventLog"])

    def test_resume_mid_second_quest(self):
        state = start_chain(heat_state(), steps(
            ("bribery_ledger", 1), ("privilege_bypass", 1)))
        for _ in range(4):
            state, _ = advance_chain(state, BY_ID)
        self.assertEqual(state["activeQuest"]["chainIndex"], 1)
        self.assertEqual(state["activeQuest"]["nodeId"], "setback")
        loaded = slot_to_campaign(campaign_to_slot(state))
        loaded, records = run_chain(loaded, BY_ID)
        self.assertEqual([r["node"] for r in records],
                         ["setback", "escalation"])
        self.assertEqual(loaded["clocks"]["heat"], 3)

    def test_repeated_quest_event_ids_stay_distinct(self):
        state = start_chain(heat_state(0), steps(
            ("bribery_ledger", 7), ("bribery_ledger", 7)))
        state, records = run_chain(state, BY_ID)
        self.assertEqual(len(state["eventLog"]),
                         len(set(state["eventLog"])))
        self.assertTrue(any(e.endswith(".chain1")
                            for e in state["eventLog"]))
        self.assertTrue(any(e.endswith(".chain2")
                            for e in state["eventLog"]))

    def test_missing_graph_raises_before_advance(self):
        state = start_chain(heat_state(), steps(
            ("bribery_ledger", 1), ("privilege_bypass", 1)))
        partial = {"quest_branch.bribery_ledger":
                   GRAPHS["bribery_ledger"]}
        with self.assertRaises(ValueError):
            chain_status(state, partial)
        with self.assertRaises(ValueError):
            advance_chain(state, partial)

    def test_plain_quest_has_no_chain(self):
        state = start_quest(new_state(), GRAPHS["bribery_ledger"],
                            seed=7)
        self.assertNotIn("chainPlan", state["activeQuest"])
        loaded = slot_to_campaign(campaign_to_slot(state))
        self.assertEqual(loaded["activeQuest"], state["activeQuest"])
        with self.assertRaises(ValueError):
            chain_status(state, BY_ID)
        with self.assertRaises(ValueError):
            advance_chain(state, BY_ID)

    def test_validator_rejects_bad_chain_plan(self):
        event = {"id": "event.test", "kind": "quest_start",
                 "deltas": [{"kind": "quest", "position": {
                     "questId": "quest.bribery_ledger",
                     "graphId": "quest_branch.bribery_ledger",
                     "nodeId": "locker_swap", "seed": 1, "step": 0,
                     "path": [],
                     "chainPlan": [
                         {"questId": "quest.managed_water",
                          "graphId": "quest_branch.managed_water",
                          "seed": 7},
                         {"questId": "quest.bribery_ledger",
                          "graphId": "quest_branch.bribery_ledger",
                          "seed": 1}],
                     "chainIndex": 0}}],
                 "narration": "x", "visibleFactIds": [],
                 "hiddenFactIds": []}
        result = validate(event, new_state())
        self.assertFalse(result["valid"])
        self.assertIn("quest_chain_current_mismatch",
                      {e["code"] for e in result["errors"]})

    def test_malformed_chains_raise(self):
        with self.assertRaises(ValueError):
            start_chain(new_state(), steps(("bribery_ledger", 7)))
        with self.assertRaises(ValueError):
            start_chain(new_state(), steps(
                ("bribery_ledger", 7), ("managed_water", "7")))

    def test_cli_demo_resumes_and_completes(self):
        out = io.StringIO()
        with patch("sys.argv", ["quest_chain_state.py"]):
            with redirect_stdout(out):
                code = main()
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["resumed"]["nodeId"], "setback")
        self.assertEqual(payload["finalClocks"]["heat"], 3)
        self.assertIsNone(payload["activeQuestAfter"])


if __name__ == "__main__":
    unittest.main()
