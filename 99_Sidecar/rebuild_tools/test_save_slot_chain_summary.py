"""Tests for save slot chain summary, queue item 118."""
import copy
import json
import tempfile
import unittest

from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain_state import save_chain_slot, start_chain
from save_slot_space import (current_space_payload,
                             lifecycle_on_summaries,
                             validate_space_payload, verify_readback)
from save_slot_ui import chain_summary, slot_summary, space_payload

GRAPHS = load_graphs()
SECRET = "fact.secret_chain_probe"


def chain_state():
    state = new_state()
    state["clocks"] = {"heat": 1, "toxicity": 0}
    state["suspectedFactIds"] = [SECRET]
    return start_chain(state, [
        {"graph": GRAPHS["bribery_ledger"], "seed": 1},
        {"graph": GRAPHS["privilege_bypass"], "seed": 1},
        {"graph": GRAPHS["managed_water"], "seed": 7}])


class SaveSlotChainSummaryTest(unittest.TestCase):
    def test_summary_carries_plan_index_and_remaining(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", chain_state(), root=tmp)
            summary = slot_summary("chain", root=tmp)
        self.assertEqual(summary["chainIndex"], 0)
        self.assertEqual(summary["chainLength"], 3)
        self.assertEqual(
            [e["questId"] for e in summary["chainPlan"]],
            ["quest.bribery_ledger", "quest.privilege_bypass",
             "quest.managed_water"])
        self.assertEqual(summary["chainRemaining"],
                         ["quest.privilege_bypass",
                          "quest.managed_water"])
        self.assertEqual(summary["chainPlan"],
                         summary["activeQuest"]["chainPlan"])

    def test_suspected_facts_stay_count_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", chain_state(), root=tmp)
            payload = current_space_payload(root=tmp)
        self.assertEqual(payload["slots"][0]["suspectedCount"], 1)
        self.assertNotIn(SECRET, json.dumps(payload))

    def test_no_chain_shape_for_old_slots(self):
        self.assertEqual(chain_summary(None), {
            "chainPlan": None, "chainIndex": None,
            "chainLength": 0, "chainRemaining": []})
        payload = validate_space_payload({"slots": [{
            "name": "slot1", "suspectedCount": 0,
            "activeQuest": None, **chain_summary(None)}],
            "slotCount": 1, "errors": []})
        self.assertIsNone(payload["slots"][0]["chainPlan"])

    def test_malformed_position_raises_before_summary(self):
        position = copy.deepcopy(chain_state()["activeQuest"])
        position["chainIndex"] = 9
        with self.assertRaises(ValueError):
            chain_summary(position)
        position = copy.deepcopy(chain_state()["activeQuest"])
        del position["chainPlan"]
        with self.assertRaises(ValueError):
            chain_summary(position)

    def test_space_validation_rejects_chain_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", chain_state(), root=tmp)
            payload = space_payload(root=tmp)
        for mutate in (
                lambda s: s.update(chainIndex=1),
                lambda s: s.update(chainLength=2),
                lambda s: s.update(chainRemaining=[]),
                lambda s: s.update(chainPlan=None),
                lambda s: s["chainPlan"][0].update(seed="1")):
            bad = copy.deepcopy(payload)
            mutate(bad["slots"][0])
            with self.assertRaises(ValueError):
                validate_space_payload(bad)

    def test_readback_verifies_chain_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", chain_state(), root=tmp)
            payload = current_space_payload(root=tmp)
        state = {"save_slots": copy.deepcopy(payload["slots"]),
                 "save_slot_count": 1, "save_slot_errors": []}
        self.assertTrue(verify_readback(state, payload))
        state["save_slots"][0]["chainIndex"] = 1
        with self.assertRaises(ValueError):
            verify_readback(state, payload)

    def test_lifecycle_copy_preserves_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_chain_slot("chain", chain_state(), root=tmp)
            payload = current_space_payload(root=tmp)
        copied = lifecycle_on_summaries(
            payload, "copy", "chain", "chain_copy")
        by_name = {s["name"]: s for s in copied["slots"]}
        self.assertEqual(by_name["chain_copy"]["chainPlan"],
                         by_name["chain"]["chainPlan"])
        self.assertEqual(by_name["chain_copy"]["chainIndex"], 0)


if __name__ == "__main__":
    unittest.main()
