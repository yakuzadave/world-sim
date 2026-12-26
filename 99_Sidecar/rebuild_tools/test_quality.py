import unittest
from quality_score import report, coverage, lint_score
from balance_report import report as balance
from character_sheet import sheet
from oracle_deck import draw
from export_diff import check as export_check
from multi_scene_runner import run as multi_run
from session_runner import run as session_run
from rename_object import plan as rename_plan
from intake_batch import scan
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

class QualityTests(unittest.TestCase):
    def test_quality(self):
        r = report(); self.assertGreater(r["lint"]["score"], 50)
        self.assertGreater(r["coverage"]["coveragePercent"], 20)
    def test_tools(self):
        self.assertEqual(balance()["abilities"], 11)
        self.assertEqual(sheet("archetype.scavenger")["resources"]["stamina"], 7)
        self.assertEqual(len(draw(7, 3)), 3)
        self.assertEqual(export_check()["draftOrHiddenLeaks"], [])
        self.assertIn("transcript", multi_run(7))
        self.assertTrue(rename_plan("faction.bone_dust_reclaimers", "Bone Tag")["references"])
        self.assertTrue(scan(ROOT / "corpus/03_Factions"))

if __name__ == "__main__":
    unittest.main()
