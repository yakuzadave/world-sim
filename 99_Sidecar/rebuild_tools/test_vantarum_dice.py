import tempfile
import unittest
from pathlib import Path

import vantarum_dice as vd


class CheckTests(unittest.TestCase):
    def test_seeded_check_reproducible(self):
        a = vd.check(modifier=5, difficulty=10, seed=7, label="Lie Low")
        b = vd.check(modifier=5, difficulty=10, seed=7, label="Lie Low")
        self.assertEqual(a, b)
        self.assertEqual(a["margin"], a["roll"] - 10)

    def test_severity_ladder(self):
        self.assertEqual(vd.severity_for_margin(0)["outcome"], "success")
        self.assertEqual(vd.severity_for_margin(-1)["severity"], 1)
        self.assertEqual(vd.severity_for_margin(-5)["severity"], 2)
        self.assertEqual(vd.severity_for_margin(-10)["severity"], 3)
        self.assertEqual(vd.severity_for_margin(10)["advantage"], 2)


class ClockTests(unittest.TestCase):
    def test_threshold_fires(self):
        r = vd.clock_advance("heat", 2, 1)
        self.assertEqual(r["to"], 3)
        self.assertEqual(r["fired"], ["Description Taken"])

    def test_crisis_resets_to_six(self):
        r = vd.clock_advance("toxicity", 9, 2)
        self.assertEqual(r["to"], 6)
        self.assertTrue(r["reset"])
        self.assertIn("Clinic or Collapse", r["fired"])


class OracleTests(unittest.TestCase):
    def test_parse_and_roll(self):
        text = "| Roll | Outcome | Trigger |\n| --- | --- | --- |\n"
        text += "\n".join(f"| {i} | outcome {i} | trigger.x |" for i in range(1, 7))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "table.md"
            path.write_text(text)
            r = vd.oracle(path, seed=3)
        self.assertIn(r["roll"], range(1, 7))
        self.assertEqual(r["outcome"], f"outcome {r['roll']}")

    def test_event_record(self):
        r = vd.check(seed=1)
        e = vd.event_record(r, actor_id="npc.auditor_rusk")
        self.assertEqual(e["validatorStatus"], "proposed")
        self.assertEqual(e["actorId"], "npc.auditor_rusk")


if __name__ == "__main__":
    unittest.main()
