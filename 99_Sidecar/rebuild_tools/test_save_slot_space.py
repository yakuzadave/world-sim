"""Tests for save_slot_space lifecycle writes and read back checks."""
import json
import tempfile
import unittest
from pathlib import Path

import save_slots
from save_slot_space import (
    current_space_payload, lifecycle_on_summaries,
    lifecycle_space_payload, main, validate_space_payload,
    verify_readback,
)

STATE = {
    "clocks": {"heat": 3, "toxicity": 1},
    "discoveredIds": ["fact.ledger.swap"],
    "suspectedIds": ["fact.hidden.one", "fact.hidden.two"],
    "standing": {},
    "debts": [],
    "resources": {"stamina": 5},
    "triggerCooldowns": {},
    "eventLog": [],
}


class SaveSlotSpaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "saves"
        self.original = save_slots.ROOT
        save_slots.ROOT = self.root
        save_slots.save_slot("slot_one", STATE)

    def tearDown(self):
        save_slots.ROOT = self.original
        self.tmp.cleanup()

    def test_copy_payload_is_space_shaped_count_only(self):
        payload = lifecycle_space_payload("copy", "slot_one", "slot_copy")
        self.assertEqual(set(payload), {"slots", "slotCount", "errors"})
        self.assertEqual(payload["slotCount"], 2)
        self.assertEqual([s["name"] for s in payload["slots"]],
                         ["slot_copy", "slot_one"])
        self.assertEqual(payload["slots"][0]["suspectedCount"], 2)
        self.assertNotIn("fact.hidden.one", json.dumps(payload))

    def test_rename_then_delete_round_trip(self):
        payload = lifecycle_space_payload(
            "rename", "slot_one", "slot_two")
        self.assertEqual([s["name"] for s in payload["slots"]],
                         ["slot_two"])
        payload = lifecycle_space_payload("delete", "slot_two")
        self.assertEqual(payload["slotCount"], 0)
        self.assertEqual(save_slots.list_slots(), [])

    def test_name_guard_and_unknown_action(self):
        for bad in ["../escape", "a/b", "", ".hidden", "white space"]:
            with self.assertRaises(ValueError):
                lifecycle_space_payload("copy", "slot_one", bad)
            with self.assertRaises(ValueError):
                lifecycle_space_payload("delete", bad)
        with self.assertRaises(ValueError):
            lifecycle_space_payload("archive", "slot_one")
        self.assertEqual(save_slots.list_slots(), ["slot_one"])

    def test_overwrite_and_missing_refused(self):
        save_slots.save_slot("slot_two", STATE)
        with self.assertRaises(FileExistsError):
            lifecycle_space_payload("rename", "slot_one", "slot_two")
        with self.assertRaises(FileNotFoundError):
            lifecycle_space_payload("delete", "nope")
        self.assertEqual(save_slots.list_slots(),
                         ["slot_one", "slot_two"])

    def test_validate_rejects_suspected_ids_and_bad_counts(self):
        payload = current_space_payload()
        leaked = json.loads(json.dumps(payload))
        leaked["slots"][0]["suspectedIds"] = ["fact.hidden.one"]
        with self.assertRaises(ValueError):
            validate_space_payload(leaked)
        nested = json.loads(json.dumps(payload))
        nested["slots"][0]["standing"] = {"hiddenFacts": ["x"]}
        with self.assertRaises(ValueError):
            validate_space_payload(nested)
        bad_count = json.loads(json.dumps(payload))
        bad_count["slotCount"] = 9
        with self.assertRaises(ValueError):
            validate_space_payload(bad_count)
        dup = json.loads(json.dumps(payload))
        dup["slots"].append(dict(dup["slots"][0]))
        dup["slotCount"] = 2
        with self.assertRaises(ValueError):
            validate_space_payload(dup)

    def test_summaries_lifecycle_mirrors_file_rules(self):
        payload = current_space_payload()
        copied = lifecycle_on_summaries(
            payload, "copy", "slot_one", "slot_copy")
        self.assertEqual([s["name"] for s in copied["slots"]],
                         ["slot_copy", "slot_one"])
        self.assertEqual(payload["slotCount"], 1)
        renamed = lifecycle_on_summaries(
            copied, "rename", "slot_copy", "slot_backup")
        self.assertEqual([s["name"] for s in renamed["slots"]],
                         ["slot_backup", "slot_one"])
        deleted = lifecycle_on_summaries(
            renamed, "delete", "slot_backup")
        self.assertEqual([s["name"] for s in deleted["slots"]],
                         ["slot_one"])
        with self.assertRaises(ValueError):
            lifecycle_on_summaries(payload, "copy", "slot_one", "slot_one")
        with self.assertRaises(FileNotFoundError):
            lifecycle_on_summaries(payload, "delete", "nope")
        with self.assertRaises(ValueError):
            lifecycle_on_summaries(payload, "rename", "slot_one", "../x")

    def test_verify_readback_space_shape(self):
        payload = lifecycle_space_payload("copy", "slot_one", "slot_copy")
        state = {"save_slots": payload["slots"],
                 "save_slot_count": 2, "save_slot_errors": []}
        self.assertTrue(verify_readback(state, payload))
        stale = {"save_slots": payload["slots"][:1],
                 "save_slot_count": 1}
        with self.assertRaises(ValueError):
            verify_readback(stale, payload)
        leaked = json.loads(json.dumps(state))
        leaked["save_slots"][0]["suspectedIds"] = ["fact.hidden.one"]
        with self.assertRaises(ValueError):
            verify_readback(leaked, payload)
        wrong = json.loads(json.dumps(state))
        wrong["save_slots"][0]["suspectedCount"] = 0
        with self.assertRaises(ValueError):
            verify_readback(wrong, payload)

    def test_cli_list_and_errors(self):
        self.assertEqual(main(["list"]), 0)
        self.assertEqual(main(["copy", "slot_one", "../escape"]), 1)
        self.assertEqual(main(["bogus"]), 2)
        self.assertEqual(save_slots.list_slots(), ["slot_one"])


if __name__ == "__main__":
    unittest.main()
