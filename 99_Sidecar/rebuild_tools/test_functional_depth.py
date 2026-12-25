"""Functional depth tests, queue item 64.

Canvas makers, export_compiler, promote, and templater_py were import
only in test_coverage. These tests run them: canvas makers write to a
temp path and validate, export bars draft and strips hidden fields,
promote writes only on a real run against a temp corpus, and the
templater subset renders dates, title chains, prompts, and user
functions. agent_packet and campaign_persistence close the last two
untested names in quality_score coverage.
"""
import contextlib
import importlib
import io
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

import frontmatter

CANVAS_MAKERS = [
    "make_abilities_canvas", "make_adopted_canvas",
    "make_attributes_canvas", "make_factions_canvas",
    "make_locations_canvas", "make_master_canvas",
    "make_regions_canvas", "make_resources_canvas",
    "make_skills_canvas", "make_triggers_canvas",
    "make_world_canvas",
]


class CanvasMakerTests(unittest.TestCase):
    def test_each_maker_writes_valid_canvas(self):
        from canvas_report import report
        for name in CANVAS_MAKERS:
            with self.subTest(maker=name):
                module = importlib.import_module(name)
                self.assertEqual(module.nid(1), module.nid(1))
                self.assertNotEqual(module.nid(1), module.nid(2))
                with tempfile.TemporaryDirectory() as tmp:
                    out = Path(tmp) / "out.canvas"
                    original = module.OUT
                    module.OUT = out
                    try:
                        with contextlib.redirect_stdout(io.StringIO()):
                            module.main()
                    finally:
                        module.OUT = original
                    data = json.loads(out.read_text(encoding="utf-8"))
                    node_ids = [n["id"] for n in data["nodes"]]
                    self.assertEqual(len(node_ids), len(set(node_ids)))
                    self.assertGreaterEqual(len(data["nodes"]), 2)
                    self.assertGreaterEqual(len(data["edges"]), 1)
                    for edge in data["edges"]:
                        self.assertIn(edge["fromNode"], node_ids)
                        self.assertIn(edge["toNode"], node_ids)
                    text = report(out)
                    self.assertIn("Validation: passed", text)
                    self.assertIn("Round trip through PyJSONCanvas: ok", text)
                    self.assertIn("Orphan nodes: 0", text)


def make_post(obj_id, status, voyage, hidden=True):
    meta = {
        "id": obj_id, "type": "quest", "name": obj_id, "status": status,
        "origin": "claude_draft", "promoted": "2026-12-25",
        "export": {"voyage": voyage, "bespoke": True},
    }
    if hidden:
        meta["hiddenInfo"] = "sealed"
        meta["hiddenFacts"] = [{"id": "fact.test", "text": "sealed"}]
    return frontmatter.Post("Body text.", **meta)


class ExportCompilerTests(unittest.TestCase):
    def setUp(self):
        self.objs = [
            (Path("a.md"), make_post("quest.ready", "ready", True)),
            (Path("b.md"), make_post("quest.draft", "draft", True)),
            (Path("c.md"), make_post("quest.bespoke", "ready", False)),
        ]

    def test_runtime_keeps_everything(self):
        from export_compiler import compile_runtime
        bundle = compile_runtime(self.objs)
        self.assertEqual(bundle["format"], "vantarum-runtime")
        self.assertEqual(len(bundle["objects"]), 3)
        self.assertEqual(
            bundle["objects"][0]["metadata"]["hiddenInfo"], "sealed")

    def test_voyage_bars_draft_and_bespoke_and_strips_hidden(self):
        from export_compiler import compile_voyage
        voyage, barred = compile_voyage(self.objs)
        self.assertEqual([o["id"] for o in voyage["objects"]],
                         ["quest.ready"])
        self.assertEqual(barred, ["quest.draft", "quest.bespoke"])
        meta = voyage["objects"][0]["metadata"]
        for key in ("hiddenInfo", "hiddenFacts", "origin", "promoted"):
            self.assertNotIn(key, meta)
        self.assertNotIn("sealed", json.dumps(voyage))


class PromoteTests(unittest.TestCase):
    def write_obj(self, root, folder, obj_id, status):
        path = root / folder / (obj_id.split(".")[-1] + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        post = frontmatter.Post(
            "Body.", id=obj_id, type="quest", name=obj_id, status=status,
            export={"voyage": False, "bespoke": True})
        path.write_text(frontmatter.dumps(post) + "\n", encoding="utf-8")
        return path

    def test_dry_run_real_run_already_ready_missing_and_templates(self):
        import promote as promote_module
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            draft = self.write_obj(root, "06_Campaigns", "quest.draft", "draft")
            self.write_obj(root, "06_Campaigns", "quest.ready", "ready")
            self.write_obj(root, "08_Templates", "quest.template", "draft")
            original = promote_module.CORPUS
            promote_module.CORPUS = root
            try:
                dry = promote_module.promote(
                    ["quest.draft", "quest.ready", "quest.absent"],
                    dry_run=True)
                self.assertTrue(dry["dryRun"])
                self.assertEqual(dry["missing"], ["quest.absent"])
                self.assertEqual(
                    frontmatter.load(draft).get("status"), "draft")

                real = promote_module.promote(
                    ["quest.draft", "quest.ready", "quest.template"])
                by_id = {row["id"]: row for row in real["promoted"]}
                self.assertTrue(by_id["quest.draft"]["promoted"])
                self.assertTrue(by_id["quest.ready"]["alreadyReady"])
                self.assertEqual(real["missing"], ["quest.template"])
                post = frontmatter.load(draft)
                self.assertEqual(post.get("status"), "ready")
                self.assertEqual(str(post.get("promoted")), "2026-12-25")
                self.assertTrue(post.get("export")["voyage"])
                self.assertTrue(post.get("export")["bespoke"])
            finally:
                promote_module.CORPUS = original


class TemplaterTests(unittest.TestCase):
    def engine(self):
        from templater_py import TemplaterPy
        return TemplaterPy(
            "Toll Gate 17", {"keeper": "Sella"},
            today=date(2026, 12, 25),
            template_path="corpus/08_Templates/Quest.md")

    def test_dates(self):
        engine = self.engine()
        self.assertEqual(engine.render('<% tp.date.now() %>'), "2026-12-25")
        self.assertEqual(
            engine.render('<% tp.date.now("YYYY-MM-DD", 2) %>'),
            "2026-12-27")
        self.assertEqual(
            engine.render('<% tp.date.tomorrow() %>'), "2026-12-26")
        self.assertEqual(
            engine.render('<% tp.date.yesterday() %>'), "2026-12-24")
        self.assertEqual(
            engine.render('<% tp.date.weekday("YYYY-MM-DD", 1) %>'),
            "2026-12-28")

    def test_title_frontmatter_prompt_and_user(self):
        engine = self.engine()
        self.assertEqual(engine.render("<% tp.file.title %>"), "Toll Gate 17")
        self.assertEqual(
            engine.render('<% tp.file.title.toLowerCase().replaceAll(" ", "_") %>'),
            "toll_gate_17")
        self.assertEqual(engine.render("<% tp.frontmatter.keeper %>"), "Sella")
        self.assertEqual(
            engine.render('<% tp.system.prompt("keeper", "none") %>'),
            "Sella")
        self.assertEqual(
            engine.render('<% tp.system.prompt("absent", "none") %>'),
            "none")
        self.assertEqual(
            engine.render('<% tp.user.slugify(tp.file.title) %>'),
            "toll_gate_17")
        self.assertEqual(
            engine.render('<% tp.user.shout("heat") %>'), "HEAT")

    def test_concat_execution_block_and_unsupported(self):
        engine = self.engine()
        self.assertEqual(
            engine.render('<% "gate: " + tp.file.title %>'),
            "gate: Toll Gate 17")
        self.assertEqual(
            engine.render('<%* tR += "heat " + tp.date.now() %>'),
            "heat 2026-12-25")
        with self.assertRaises(ValueError):
            engine.render("<% tp.file.delete() %>")
        with self.assertRaises(ValueError):
            engine.render("<%* evil() %>")


class RemainingCoverageTests(unittest.TestCase):
    def test_agent_packet_roles(self):
        from agent_packet import ROLES, packets
        result = packets()
        self.assertEqual(sorted(result), sorted(ROLES))
        self.assertEqual(len(result), 7)
        for text in result.values():
            self.assertTrue(str(text).strip())

    def test_campaign_persistence_round_trip(self):
        from campaign_persistence import load, save
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            saved = save({"clocks": {"heat": 3, "toxicity": 0}}, path)
            loaded = load(path)
            self.assertEqual(loaded.clocks, saved.clocks)
            self.assertEqual(loaded.clocks["heat"], 3)


if __name__ == "__main__":
    unittest.main()
