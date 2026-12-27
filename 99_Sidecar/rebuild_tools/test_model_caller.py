"""Model caller adapter tests, queue item 86. Recorded fake only."""
import json
import unittest

from agent_runtime import run as run_scene
from model_caller import (HiddenLeakError, ModelCallError, ModelCaller,
                          RecordedFakeTransport, sanitize)

TRUTH = "the ledger clerk skims every third toll"
VARS = {"events": "[]", "visible_facts": "toll paid",
        "scene_packet": "{}", "campaign_state": "{}", "quest": "toll",
        "hidden_count": 1, "action": "pay", "modifier": 5,
        "difficulty": 10, "faction": "none", "standing": 0, "heat": 0,
        "npc": "none", "location": "toll gate", "event_log": "[]",
        "component": "runtime event"}


class ModelCallerTests(unittest.TestCase):
    def test_renderer_through_runtime_commits(self):
        fake = RecordedFakeTransport(
            {"renderer": "The clerk counts twice, then nods."})
        caller = ModelCaller(transport=fake, forbidden_texts=[TRUTH])
        result = run_scene(handlers=caller.handlers(["renderer"]),
                           fact_truths={"fact.toll": TRUTH})
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["rendered"],
                         "The clerk counts twice, then nods.")
        self.assertEqual(len(fake.requests), 1)
        self.assertNotIn(TRUTH, json.dumps(fake.requests))
        self.assertEqual(caller.calls[0]["node"], "renderer")
        self.assertNotIn("prompt", caller.calls[0])

    def test_outbound_guard_refuses_before_transport(self):
        fake = RecordedFakeTransport({"renderer": "clean"})
        caller = ModelCaller(transport=fake, forbidden_texts=[TRUTH])
        with self.assertRaises(HiddenLeakError):
            caller.call("renderer", dict(VARS, visible_facts=TRUTH))
        self.assertEqual(fake.requests, [])

    def test_inbound_guard_rejects_and_handler_withholds(self):
        fake = RecordedFakeTransport({"renderer": f"Truth: {TRUTH}"})
        caller = ModelCaller(transport=fake, forbidden_texts=[TRUTH])
        with self.assertRaises(HiddenLeakError):
            caller.call("renderer", VARS)
        result = run_scene(handlers=caller.handlers(["renderer"]),
                           fact_truths={"fact.toll": TRUTH})
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["rendered"], "[withheld]")
        self.assertNotIn(TRUTH, json.dumps(result))

    def test_external_needs_approval_and_transport_required(self):
        fake = RecordedFakeTransport({"renderer": "clean"})
        with self.assertRaises(ModelCallError):
            ModelCaller(transport=fake, external=True)
        self.assertEqual(fake.requests, [])
        approved = ModelCaller(transport=fake, external=True, approved=True)
        self.assertEqual(approved.call("renderer", VARS), "clean")
        with self.assertRaises(ModelCallError):
            ModelCaller().call("renderer", VARS)

    def test_deterministic_nodes_and_unrecorded_refused(self):
        fake = RecordedFakeTransport({})
        caller = ModelCaller(transport=fake)
        for node in ("mechanics", "validator", "commit"):
            with self.assertRaises(ModelCallError):
                caller.call(node, VARS)
            with self.assertRaises(ModelCallError):
                caller.handler(node)
        with self.assertRaises(ModelCallError):
            caller.call("renderer", VARS)

    def test_sanitize_drops_hidden_fields_keeps_count(self):
        payload = {"hiddenFactCount": 2, "hiddenInfo": TRUTH,
                   "nested": [{"factTruths": {"fact.toll": TRUTH},
                               "name": "clerk"}]}
        clean = sanitize(payload)
        self.assertEqual(clean["hiddenFactCount"], 2)
        self.assertNotIn(TRUTH, json.dumps(clean))
        self.assertEqual(clean["nested"][0]["name"], "clerk")

    def test_rubric_json_and_bad_reply(self):
        fake = RecordedFakeTransport(
            {"rubric": ['{"verdict": "accept", "score": 2.5}',
                        "not json"]})
        caller = ModelCaller(transport=fake)
        reply = caller.call("rubric", VARS)
        self.assertEqual(reply["verdict"], "accept")
        with self.assertRaises(ModelCallError):
            caller.call("rubric", VARS)

    def test_recorded_queue_order_and_transport_failure(self):
        fake = RecordedFakeTransport({"summarizer": ["first", "second"]})
        caller = ModelCaller(transport=fake)
        self.assertEqual(caller.call("summarizer", VARS), "first")
        self.assertEqual(caller.call("summarizer", VARS), "second")
        with self.assertRaises(ModelCallError):
            caller.call("summarizer", VARS)

        def broken(request):
            raise OSError("recorded outage")

        with self.assertRaises(ModelCallError):
            ModelCaller(transport=broken).call("renderer", VARS)


if __name__ == "__main__":
    unittest.main()
