import unittest

from clock_bounds import (apply_policy, clock_effects,
                          render_markdown, risk_rows, summarize)


class ClockBoundsTests(unittest.TestCase):
    def test_effect_census(self):
        effects = clock_effects()
        self.assertEqual(len(effects), 23)
        relief = [e for e in effects if e["amount"] < 0]
        surge = [e for e in effects if e["amount"] > 1]
        self.assertEqual(len(relief), 2)
        self.assertEqual(len(surge), 13)
        self.assertTrue(all(e["amount"] == -1 for e in relief))

    def test_reject_crossings(self):
        self.assertFalse(apply_policy(0, -1, "reject")["valid"])
        self.assertFalse(apply_policy(9, 2, "reject")["valid"])
        self.assertTrue(apply_policy(9, 1, "reject")["valid"])
        self.assertTrue(apply_policy(1, -1, "reject")["valid"])

    def test_clamp_floor_and_cap(self):
        floor = apply_policy(0, -1, "clamp")
        self.assertEqual(floor["applied"], 0)
        self.assertEqual(floor["stored"], 0)
        self.assertEqual(floor["status"], "clamped_noop")
        cap = apply_policy(9, 2, "clamp")
        self.assertEqual(cap["applied"], 1)
        self.assertTrue(cap["crisis"])
        self.assertEqual(cap["stored"], 6)
        self.assertEqual(cap["thresholds"], [10])

    def test_clamp_leaves_in_range_alone(self):
        outcome = apply_policy(8, 2, "clamp")
        self.assertEqual(outcome["applied"], 2)
        self.assertEqual(outcome["status"], "applied")
        self.assertTrue(outcome["crisis"])
        relief = apply_policy(3, -1, "clamp")
        self.assertEqual(relief["stored"], 2)
        self.assertEqual(relief["thresholds"], [])

    def test_drop_loses_crisis(self):
        outcome = apply_policy(9, 2, "drop")
        self.assertEqual(outcome["applied"], 0)
        self.assertEqual(outcome["stored"], 9)
        self.assertFalse(outcome["crisis"])

    def test_bar_rewrites_everywhere(self):
        self.assertEqual(
            apply_policy(5, -1, "bar")["status"], "barred")
        rewritten = apply_policy(0, 2, "bar")
        self.assertEqual(rewritten["applied"], 1)
        self.assertEqual(rewritten["status"], "rewritten")

    def test_summary_counts(self):
        summary = summarize()
        self.assertEqual(summary["reject"]["cells"], 230)
        self.assertEqual(summary["reject"]["rejected"], 15)
        self.assertEqual(summary["clamp"]["clamped"], 13)
        self.assertEqual(summary["clamp"]["clamped_noop"], 2)
        self.assertEqual(summary["drop"]["dropped"], 15)
        self.assertGreater(summary["clamp"]["crisis"],
                           summary["drop"]["crisis"])

    def test_risk_rows(self):
        rows = risk_rows()
        self.assertEqual(len(rows), 15)
        self.assertEqual(
            sum(1 for r in rows if r["bound"] == "floor"), 2)
        self.assertEqual(
            sum(1 for r in rows if r["bound"] == "cap"), 13)

    def test_bad_inputs_raise(self):
        with self.assertRaises(ValueError):
            apply_policy(10, 1, "clamp")
        with self.assertRaises(ValueError):
            apply_policy(0, 0, "clamp")
        with self.assertRaises(ValueError):
            apply_policy(0, 1, "store_it_anyway")

    def test_render_is_draft_proposal(self):
        text = render_markdown()
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("voyage: false", text)
        self.assertIn("Proposal only", text)
        self.assertNotIn("\u2014", text)


if __name__ == "__main__":
    unittest.main()
