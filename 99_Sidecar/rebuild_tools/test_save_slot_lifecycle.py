"""Tests for save slot rename copy delete lifecycle helpers."""
import json
import tempfile
import unittest
from pathlib import Path

import save_slots
from save_slot_ui import lifecycle_payload, main

STATE = {
    "clocks": {"heat": 3, "toxicity": 1},
    "discoveredIds": ["fact.ledger.swap"],
    "suspectedIds": ["fact.hidden.one"],
    "standing": {},
    "debts": [],
    "resources": {"stamina": 5},
    "triggerCooldowns": {},
    "eventLog": [],
}


class SaveSlotLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "saves"
        self.original = save_slots.ROOT
        save_slots.ROOT = self.root
        save_slots.save_slot("slot_one", STATE)

    def tearDown(self):
        save_slots.ROOT = self.original
        self.tmp.cleanup()

    def test_rename_moves_slot_and_refreshes_payload(self):
        payload = lifecycle_payload("rename", "slot_one", "slot_two")
        self.assertEqual(payload["action"], "rename")
        self.assertEqual([s["name"] for s in payload["slots"]],
                         ["slot_two"])
        self.assertEqual(save_slots.list_slots(), ["slot_two"])
        self.assertEqual(
            save_slots.load_slot("slot_two").clocks["heat"], 3)
        self.assertNotIn("fact.hidden.one", json.dumps(payload))

    def test_copy_duplicates_without_moving_source(self):
        payload = lifecycle_payload("copy", "slot_one", "slot_copy")
        self.assertEqual([s["name"] for s in payload["slots"]],
                         ["slot_copy", "slot_one"])
        save_slots.delete_slot("slot_copy")
        self.assertEqual(save_slots.list_slots(), ["slot_one"])

    def test_delete_removes_slot_and_refreshes_payload(self):
        payload = lifecycle_payload("delete", "slot_one")
        self.assertEqual(payload["slotCount"], 0)
        self.assertEqual(payload["slots"], [])
        self.assertEqual(save_slots.list_slots(), [])

    def test_overwrite_refused_for_rename_and_copy(self):
        save_slots.save_slot("slot_two", STATE)
        for action in (save_slots.rename_slot, save_slots.copy_slot):
            with self.assertRaises(FileExistsError):
                action("slot_one", "slot_two")
        self.assertEqual(save_slots.list_slots(),
                         ["slot_one", "slot_two"])

    def test_missing_source_and_missing_delete_raise(self):
        with self.assertRaises(FileNotFoundError):
            save_slots.rename_slot("nope", "slot_two")
        with self.assertRaises(FileNotFoundError):
            save_slots.copy_slot("nope", "slot_two")
        with self.assertRaises(FileNotFoundError):
            save_slots.delete_slot("nope")

    def test_name_guard_covers_every_lifecycle_name(self):
        for bad in ["../escape", "a/b", "", ".hidden", "white space"]:
            with self.assertRaises(ValueError):
                save_slots.rename_slot("slot_one", bad)
            with self.assertRaises(ValueError):
                save_slots.copy_slot(bad, "slot_two")
            with self.assertRaises(ValueError):
                save_slots.delete_slot(bad)
        self.assertEqual(save_slots.list_slots(), ["slot_one"])

    def test_same_name_and_unknown_action_rejected(self):
        with self.assertRaises(ValueError):
            save_slots.rename_slot("slot_one", "slot_one")
        with self.assertRaises(ValueError):
            save_slots.copy_slot("slot_one", "slot_one")
        with self.assertRaises(ValueError):
            lifecycle_payload("archive", "slot_one")
        with self.assertRaises(ValueError):
            lifecycle_payload("delete", "slot_one", "slot_two")

    def test_explicit_root_and_cli_delete(self):
        other = Path(self.tmp.name) / "other"
        save_slots.save_slot("elsewhere", STATE, root=other)
        save_slots.rename_slot("elsewhere", "moved", root=other)
        self.assertEqual(save_slots.list_slots(root=other), ["moved"])
        self.assertEqual(main(["delete", "slot_one"]), 0)
        self.assertEqual(save_slots.list_slots(), [])
        self.assertEqual(main(["delete", "slot_one"]), 1)
        self.assertEqual(main(["bogus"]), 2)


if __name__ == "__main__":
    unittest.main()
