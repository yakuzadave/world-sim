"""Tests for save slot UI summaries and slot name guard."""
import json
import tempfile
import unittest
from pathlib import Path

import save_slots
from save_slot_ui import slot_summary, space_payload, valid_slot_name

STATE = {
    "clocks": {"toxicity": 1, "heat": 3},
    "discoveredIds": ["fact.ledger.swap"],
    "suspectedIds": ["fact.hidden.one", "fact.hidden.two"],
    "standing": {"faction.chain_choir": 2},
    "debts": [{"creditor": "faction.guild", "amount": 40}],
    "resources": {"stamina": 5},
    "triggerCooldowns": {"trigger.heat_crisis": 1},
    "eventLog": [],
}


class SaveSlotUiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "saves"
        self.original = save_slots.ROOT
        save_slots.ROOT = self.root

    def tearDown(self):
        save_slots.ROOT = self.original
        self.tmp.cleanup()

    def test_summary_counts_suspected_without_ids(self):
        save_slots.save_slot("slot_one", STATE)
        summary = slot_summary("slot_one")
        self.assertEqual(summary["clocks"], {"heat": 3, "toxicity": 1})
        self.assertEqual(summary["discoveredFactIds"],
                         ["fact.ledger.swap"])
        self.assertEqual(summary["suspectedCount"], 2)
        self.assertEqual(summary["debtCount"], 1)
        self.assertEqual(summary["eventCount"], 0)
        self.assertNotIn("fact.hidden.one", json.dumps(summary))
        self.assertTrue(summary["modifiedAt"].endswith("+00:00"))

    def test_payload_lists_slots_sorted(self):
        save_slots.save_slot("slot_b", STATE)
        save_slots.save_slot("slot_a", STATE)
        payload = space_payload()
        self.assertEqual(payload["slotCount"], 2)
        self.assertEqual([s["name"] for s in payload["slots"]],
                         ["slot_a", "slot_b"])
        self.assertEqual(payload["errors"], [])

    def test_payload_reports_bad_slot_without_blanking(self):
        save_slots.save_slot("good", STATE)
        (self.root / "broken.json").write_text("{not json")
        payload = space_payload()
        self.assertEqual(payload["slotCount"], 1)
        self.assertEqual(payload["errors"][0]["name"], "broken")

    def test_empty_root_payload(self):
        payload = space_payload(root=Path(self.tmp.name) / "missing")
        self.assertEqual(payload, {"slots": [], "slotCount": 0,
                                   "errors": []})

    def test_name_guard_blocks_traversal(self):
        for bad in ["../escape", "a/b", "", ".hidden", "white space"]:
            self.assertFalse(valid_slot_name(bad), bad)
            with self.assertRaises(ValueError):
                save_slots.save_slot(bad, STATE)
            with self.assertRaises(ValueError):
                slot_summary(bad)
        self.assertTrue(valid_slot_name("slot-1_A"))

    def test_missing_slot_raises(self):
        with self.assertRaises(FileNotFoundError):
            slot_summary("nope")


if __name__ == "__main__":
    unittest.main()
