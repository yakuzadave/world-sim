"""Tests for playtest_transcript_two, queue item 90."""
import json
import unittest

from playtest_transcript_two import (TRUTH, build_transcript,
                                     render_markdown, routed_path)


class PlaytestTranscriptTwoTests(unittest.TestCase):
    def test_seed_route_lands_costly_win(self):
        graph, routed = routed_path(seed=7)
        self.assertEqual(graph["id"], "quest_branch.bribery_ledger")
        self.assertEqual(routed["finalNode"], "costly_win")
        self.assertEqual(routed["path"][0]["node"], "locker_swap")
        self.assertEqual(routed["path"][0]["via"], "success")
        self.assertEqual(routed["path"][0]["roll"], 14)
        self.assertEqual(routed["path"][0]["margin"], 2)
        self.assertEqual(routed["events"][0]["validatorStatus"],
                         "proposed")

    def test_three_scenes_commit_with_one_repair(self):
        transcript = build_transcript(seed=7)
        self.assertEqual(transcript["status"], "committed")
        self.assertEqual(transcript["scenesCommitted"], 3)
        self.assertEqual(transcript["repairs"], 1)
        self.assertEqual(transcript["revises"], 0)
        self.assertEqual(transcript["finalClocks"],
                         {"heat": 1, "toxicity": 0})
        self.assertEqual(transcript["eventLog"][1],
                         "event.branch.leak")

    def test_scene_one_check_matches_branch_check(self):
        transcript = build_transcript(seed=7)
        check = transcript["scenes"][0]["check"]
        self.assertEqual(check["formula"], "1d20+3")
        self.assertEqual(check["roll"], 14)
        self.assertEqual(check["difficulty"], 12)
        self.assertEqual(check["outcome"], "success")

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
        self.assertEqual(rubric["criteria"]["branchRoute"], 3)
        self.assertEqual(rubric["criteria"]["narration"], 1)
        gates = [v for k, v in rubric["criteria"].items()
                 if k != "narration"]
        self.assertTrue(all(v == 3 for v in gates))
        self.assertGreaterEqual(rubric["average"], 2.5)

    def test_markdown_frontmatter_and_draft_status(self):
        text = render_markdown(build_transcript(seed=7))
        self.assertIn("id: vantarum.synthesis.playtest_quest_branch_45",
                      text)
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("voyage: false", text)
        self.assertIn("costly_win", text)


if __name__ == "__main__":
    unittest.main()
