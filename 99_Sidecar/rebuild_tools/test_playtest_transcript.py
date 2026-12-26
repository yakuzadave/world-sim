"""Tests for playtest_transcript, queue item 79."""
import json
import unittest

from playtest_transcript import TRUTH, build_transcript, render_markdown


class PlaytestTranscriptTests(unittest.TestCase):
    def test_three_scenes_commit_with_one_repair(self):
        transcript = build_transcript(seed=7)
        self.assertEqual(transcript["status"], "committed")
        self.assertEqual(transcript["scenesCommitted"], 3)
        self.assertEqual(transcript["repairs"], 1)
        self.assertEqual(transcript["revises"], 0)
        self.assertEqual(transcript["finalClocks"],
                         {"heat": 1, "toxicity": 0})
        self.assertEqual(transcript["eventLog"],
                         ["event.runtime.7.1", "event.live.leak",
                          "event.runtime.9.1"])

    def test_hidden_truth_absent_everywhere(self):
        transcript = build_transcript(seed=7)
        self.assertNotIn(TRUTH, json.dumps(transcript))
        self.assertNotIn(TRUTH, render_markdown(transcript))
        self.assertIn("[withheld]",
                      transcript["scenes"][1]["rendered"])

    def test_validator_reject_repair_accept_sequence(self):
        transcript = build_transcript(seed=7)
        scene_two = [(e["node"], e["status"])
                     for e in transcript["log"] if e["scene"] == 2]
        self.assertIn(("validator", "rejected"), scene_two)
        self.assertIn(("repair", "ok"), scene_two)
        self.assertEqual(
            [n for n, _ in scene_two].count("validator"), 2)
        delta = transcript["scenes"][1]["event"]["deltas"][0]
        self.assertTrue(delta["reason"])

    def test_rubric_accept_with_narration_weak(self):
        rubric = build_transcript(seed=7)["rubric"]
        self.assertTrue(rubric["accept"])
        self.assertEqual(rubric["criteria"]["narration"], 1)
        gates = [v for k, v in rubric["criteria"].items()
                 if k != "narration"]
        self.assertTrue(all(v == 3 for v in gates))
        self.assertGreaterEqual(rubric["average"], 2.5)

    def test_markdown_frontmatter_and_draft_status(self):
        text = render_markdown(build_transcript(seed=7))
        self.assertIn("id: vantarum.synthesis.playtest_live_loop_42",
                      text)
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("voyage: false", text)


if __name__ == "__main__":
    unittest.main()
