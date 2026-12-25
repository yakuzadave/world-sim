import importlib, unittest

MODULES = ["apply_renames","audit_corpus","batch_runner","build_corpus",
"canvas_report","character_check","corpus_query","draft_gap_fill",
"export_compiler","intake_batch","make_abilities_canvas","make_adopted_canvas",
"make_attributes_canvas","make_factions_canvas","make_locations_canvas",
"make_master_canvas","make_regions_canvas","make_resources_canvas",
"make_skills_canvas","make_templates","make_triggers_canvas","make_world_canvas",
"new_object","promote","push_world_sim","quality_score","render_template",
"session_runner","templater_py","wire_world"]

class CoverageTests(unittest.TestCase):
    def test_modules_import(self):
        for name in MODULES:
            module = importlib.import_module(name)
            self.assertTrue(module)
    def test_session_runner(self):
        from session_runner import run
        self.assertIn("summary", str(run(seed=7)).lower())

if __name__ == "__main__":
    unittest.main()
