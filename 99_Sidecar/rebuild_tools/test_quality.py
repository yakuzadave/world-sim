import unittest
from quality_score import report, coverage, lint_score, improvement_areas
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
    def test_improvement_areas_clean(self):
        # Every live check passing yields no areas. The one intentional
        # empty requirements field stays off the list.
        self.assertEqual(improvement_areas(parser_gate_pass=241, parser_files=241,
                                           empty_fields={"requirements": 1}), [])
        self.assertEqual(improvement_areas(), [])
    def test_improvement_areas_branches(self):
        cases = [
            ({"contract_errors": 2}, "contract errors: 2"),
            ({"schema_errors": ["a missing wants"]}, "schema lint errors: 1"),
            ({"below_accept": ["item.x"]}, "objects below rubric accept: item.x"),
            ({"parser_missing": 3, "parser_gate_pass": 10, "parser_files": 12},
             "parser gate failures: 2 of 12 files, 3 missing contract fields"),
            ({"untested": ["foo_tool"]}, "untested tools coverage: foo_tool"),
            ({"empty_fields": {"areas": 4}}, "empty fields census: areas 4"),
            ({"empty_fields": {"requirements": 3}}, "empty fields census: requirements 2"),
        ]
        for kwargs, expected in cases:
            self.assertEqual(improvement_areas(**kwargs), [expected], kwargs)
    def test_improvement_areas_live(self):
        # Live report areas match live checks, resolved areas absent.
        r = report()
        self.assertNotIn("template Templater syntax parser gate", r["lint"]["improvementAreas"])
        if not r["coverage"]["untested"]:
            self.assertFalse(any(a.startswith("untested") for a in r["lint"]["improvementAreas"]))
        self.assertEqual(r["lint"]["emptyFields"], {"requirements": 1})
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
