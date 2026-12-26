"""Tests for live_loop scene chaining and validator repair."""
import json
import tempfile
import unittest
from pathlib import Path

import save_slots
from agent_runtime import read_log
from campaign_state import new_state
from live_loop import load_state, run_loop, save_state

TRUTH = "the ledger page was swapped before dawn"


class LiveLoopTests(unittest.TestCase):
    def test_scenes_chain_committed_state_in_order(self):
        result = run_loop(seed=7)
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["scenesRun"], 3)
        self.assertEqual(result["scenesCommitted"], 3)
        self.assertEqual(result["state"]["eventLog"],
                         ["event.runtime.7.1", "event.runtime.8.1",
                          "event.runtime.9.1"])
        self.assertEqual(result["state"]["lastEventId"],
                         "event.runtime.9.1")
        scenes = [entry["scene"] for entry in result["log"]]
        self.assertEqual(scenes, sorted(scenes))
        seqs = [entry["seq"] for entry in result["log"]]
        self.assertEqual(seqs, list(range(1, len(seqs) + 1)))

    def test_clock_pressure_carries_into_next_scene(self):
        scenes = [{"action": "shout", "modifier": -10, "difficulty": 30},
                   {"action": "shout again", "modifier": -10,
                    "difficulty": 30}]
        result = run_loop(scenes=scenes, seed=7)
        self.assertEqual(result["status"], "committed")
        self.assertEqual([r["clocks"]["heat"] for r in result["results"]],
                         [1, 2])
        self.assertEqual(result["state"]["clocks"]["heat"], 2)

    def test_validator_repair_inside_loop_commits(self):
        event = {"id": "event.live.leak", "kind": "check",
                 "deltas": [{"kind": "clock", "clock": "heat",
                             "amount": 1}],
                 "narration": f"Witnesses mutter that {TRUTH}.",
                 "visibleFactIds": ["fact.ledger.swap"],
                 "hiddenFactIds": ["fact.ledger.swap"]}
        scenes = [{"action": "negotiate"},
                  {"action": "read the ledger", "eventOverride": event,
                   "factTruths": {"fact.ledger.swap": TRUTH}},
                  {"action": "leave"}]
        result = run_loop(scenes=scenes, seed=7)
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["scenesCommitted"], 3)
        self.assertEqual(result["repairs"], 1)
        self.assertNotIn(TRUTH, json.dumps(result))
        self.assertIn("[withheld]", result["results"][1]["rendered"])
        nodes = [e["node"] for e in result["log"] if e["scene"] == 2]
        self.assertEqual(nodes.count("validator"), 2)
        self.assertEqual(nodes.count("repair"), 1)

    def test_rejected_scene_stops_loop_on_last_commit(self):
        event = {"id": "event.live.bad", "kind": "check",
                 "deltas": [{"kind": "clock", "clock": "dread",
                             "amount": 1, "reason": "rumor"}],
                 "narration": "A quiet room.", "visibleFactIds": [],
                 "hiddenFactIds": []}
        scenes = [{"action": "negotiate"},
                  {"action": "listen", "eventOverride": event},
                  {"action": "never runs"}]
        result = run_loop(scenes=scenes, seed=7)
        self.assertEqual(result["status"], "rejected")
        self.assertEqual(result["scenesRun"], 2)
        self.assertEqual(result["scenesCommitted"], 1)
        self.assertEqual(result["state"]["eventLog"],
                         ["event.runtime.7.1"])
        self.assertIsNone(result["results"][1]["rendered"])

    def test_input_state_is_not_mutated(self):
        state = new_state()
        result = run_loop(scenes=[{"action": "negotiate"}], seed=7,
                          state=state)
        self.assertEqual(result["status"], "committed")
        self.assertEqual(state["eventLog"], [])

    def test_determinism_and_log_round_trip(self):
        first = run_loop(seed=11)
        second = run_loop(seed=11)
        self.assertEqual(first["log"], second["log"])
        self.assertEqual(first["state"], second["state"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live.jsonl"
            from agent_runtime import write_log
            written = write_log(path, first["log"])
            self.assertEqual(written, len(first["log"]))
            self.assertEqual(read_log(path), first["log"])

    def test_state_save_load_round_trip(self):
        result = run_loop(scenes=[{"action": "negotiate"}], seed=7)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            save_state(result["state"], path)
            self.assertEqual(load_state(path), result["state"])
            resumed = run_loop(scenes=[{"action": "leave"}], seed=20,
                               state=load_state(path))
        self.assertEqual(resumed["status"], "committed")
        self.assertEqual(resumed["state"]["eventLog"],
                         ["event.runtime.7.1", "event.runtime.20.1"])

    def test_save_slots_round_trip_in_temp_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            original = save_slots.ROOT
            save_slots.ROOT = Path(tmp) / "saves"
            try:
                save_slots.save_slot("slot_one",
                                     {"clocks": {"heat": 2,
                                                 "toxicity": 0}})
                self.assertEqual(save_slots.list_slots(), ["slot_one"])
                loaded = save_slots.load_slot("slot_one")
            finally:
                save_slots.ROOT = original
        self.assertEqual(loaded.clocks, {"heat": 2, "toxicity": 0})


if __name__ == "__main__":
    unittest.main()
