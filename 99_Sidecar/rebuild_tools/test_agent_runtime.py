"""Tests for agent_runtime prompt chain execution log."""
import json
import tempfile
import unittest
from pathlib import Path

from agent_runtime import read_log, run, write_log
from campaign_state import new_state

TRUTH = "the ledger page was swapped before dawn"


class AgentRuntimeTests(unittest.TestCase):
    def test_happy_path_commits_with_ordered_log(self):
        result = run(seed=7)
        self.assertEqual(result["status"], "committed")
        nodes = [entry["node"] for entry in result["log"]]
        self.assertEqual(nodes, ["intake", "contract_check", "director",
                                 "mechanics", "faction", "npc", "validator",
                                 "renderer", "summarizer", "rubric",
                                 "commit", "next_scene"])
        seqs = [entry["seq"] for entry in result["log"]]
        self.assertEqual(seqs, list(range(1, len(seqs) + 1)))
        self.assertEqual(result["state"]["eventLog"], ["event.runtime.7.1"])
        self.assertTrue(result["rendered"])
        templated = [e for e in result["log"] if e["template"]]
        self.assertTrue(all(e["promptHash"] for e in templated))

    def test_failure_moves_heat_with_reason(self):
        result = run(seed=7, modifier=-10, difficulty=30)
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["check"]["outcome"], "failure")
        self.assertEqual(result["state"]["clocks"]["heat"], 1)
        delta = result["event"]["deltas"][0]
        self.assertEqual(delta["reason"], "public failure draws attention")

    def test_hidden_leak_repaired_once_and_never_logged(self):
        event = {"id": "event.runtime.leak", "kind": "check",
                 "deltas": [{"kind": "clock", "clock": "heat", "amount": 1}],
                 "narration": f"Witnesses mutter that {TRUTH}.",
                 "visibleFactIds": ["fact.ledger.swap"],
                 "hiddenFactIds": ["fact.ledger.swap"]}
        result = run(seed=7, event_override=event,
                     fact_truths={"fact.ledger.swap": TRUTH})
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["repairs"], 1)
        nodes = [entry["node"] for entry in result["log"]]
        self.assertEqual(nodes.count("validator"), 2)
        self.assertEqual(nodes.count("repair"), 1)
        self.assertNotIn(TRUTH, json.dumps(result))
        self.assertIn("[withheld]", result["rendered"])
        self.assertEqual(result["state"]["clocks"]["heat"], 1)

    def test_unrepairable_event_rejected_state_unchanged(self):
        state = new_state()
        event = {"id": "event.runtime.bad", "kind": "check",
                 "deltas": [{"kind": "clock", "clock": "dread",
                             "amount": 1, "reason": "rumor"}],
                 "narration": "A quiet room.", "visibleFactIds": [],
                 "hiddenFactIds": []}
        result = run(seed=7, state=state, event_override=event)
        self.assertEqual(result["status"], "rejected")
        self.assertIsNone(result["rendered"])
        self.assertEqual(result["state"]["eventLog"], [])
        self.assertEqual(result["state"]["clocks"], {"heat": 0, "toxicity": 0})
        nodes = [entry["node"] for entry in result["log"]]
        self.assertNotIn("renderer", nodes)
        self.assertNotIn("commit", nodes)

    def test_rubric_revise_loop_is_bounded(self):
        def always_revise(node, ctx):
            return {"verdict": "revise", "score": 0.0}
        result = run(seed=7, handlers={"rubric": always_revise})
        self.assertEqual(result["status"], "revise_exhausted")
        self.assertEqual(result["revises"], 1)
        nodes = [entry["node"] for entry in result["log"]]
        self.assertEqual(nodes.count("director"), 2)
        self.assertNotIn("commit", nodes)
        self.assertEqual(result["state"]["eventLog"], [])

    def test_log_file_round_trip_and_determinism(self):
        first = run(seed=11)
        second = run(seed=11)
        self.assertEqual(first["log"], second["log"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "runtime.jsonl"
            written = write_log(path, first["log"])
            self.assertEqual(written, len(first["log"]))
            self.assertEqual(read_log(path), first["log"])

    def test_step_limit_stops_run(self):
        result = run(seed=7, max_steps=3)
        self.assertEqual(result["status"], "step_limit")
        self.assertEqual(result["state"]["eventLog"], [])


if __name__ == "__main__":
    unittest.main()
