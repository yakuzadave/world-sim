"""Recorded transport playtest tests, queue item 96."""
import json
import unittest

from playtest_recorded_transport import (RECORDED, TRUTH,
                                        build_transcript,
                                        guard_probes,
                                        narration_score,
                                        render_markdown,
                                        run_recorded)


class RecordedTransportPlaytestTests(unittest.TestCase):
    def test_three_scenes_commit_on_recorded_prose(self):
        result, fake, caller = run_recorded()
        self.assertEqual(result["status"], "committed")
        self.assertEqual(result["scenesCommitted"], 3)
        self.assertEqual([s["rendered"] for s in result["results"]],
                         RECORDED["renderer"])
        self.assertEqual([s["summary"] for s in result["results"]],
                         RECORDED["summarizer"])
        self.assertEqual(len(fake.requests), 6)
        self.assertEqual([c["node"] for c in caller.calls],
                         ["renderer", "summarizer"] * 3)

    def test_truth_in_no_prompt_result_or_transcript(self):
        result, fake, _caller = run_recorded()
        self.assertNotIn(TRUTH, json.dumps(fake.requests))
        self.assertNotIn(TRUTH, json.dumps(result))
        transcript = build_transcript()
        self.assertNotIn(TRUTH, json.dumps(transcript))
        self.assertNotIn(TRUTH, render_markdown(transcript))

    def test_guard_probes_block_leak_and_external(self):
        probes = guard_probes()
        self.assertTrue(probes["inboundLeakBlocked"])
        self.assertTrue(probes["externalRefusedWithoutApproval"])

    def test_narration_rescores_to_two_and_caps(self):
        score, checks = narration_score(RECORDED["renderer"],
                                        RECORDED["summarizer"])
        self.assertEqual(score, 2)
        self.assertTrue(all(checks.values()))

    def test_thin_or_repeated_prose_stays_at_one(self):
        thin, _checks = narration_score(["Short."] * 3, ["Same."] * 3)
        self.assertEqual(thin, 1)
        withheld, checks = narration_score(
            ["[withheld] " + "x" * 90] * 3, RECORDED["summarizer"])
        self.assertEqual(withheld, 1)
        self.assertFalse(checks["nothingWithheld"])

    def test_transcript_rubric_and_determinism(self):
        transcript = build_transcript()
        rubric = transcript["rubric"]
        self.assertEqual(transcript["externalCalls"], 0)
        self.assertEqual(rubric["criteria"]["narration"], 2)
        self.assertTrue(rubric["accept"])
        self.assertTrue(rubric["promotionReady"])
        repeat = build_transcript()
        self.assertEqual(transcript["log"], repeat["log"])
        self.assertEqual(transcript["eventLog"], repeat["eventLog"])

    def test_markdown_is_draft_bespoke(self):
        text = render_markdown(build_transcript())
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("voyage: false", text)
        self.assertIn("Narration", text)


if __name__ == "__main__":
    unittest.main()
