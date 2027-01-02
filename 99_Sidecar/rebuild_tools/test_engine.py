import unittest
from corpus_loader import load_objects, by_type
from contract_validator import validate
from rubric_scorer import score_corpus
from name_lint import lint as name_lint
from parser import parse_file
from prompt_chain import render, chain, TEMPLATES
from story_router import route, DEMO_GRAPH
from trigger_engine import evaluate
from index_generator import indexes
from orchestrator import plan, prompt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

class EngineTests(unittest.TestCase):
    def test_corpus(self):
        self.assertEqual(len(load_objects()), 258)
        self.assertEqual(len(by_type("quest")), 18)
    def test_contracts_rubric(self):
        self.assertEqual(validate()["errorCount"], 0)
        score = score_corpus(); self.assertEqual(score["accept"], 258)
        self.assertEqual(name_lint()["bannedNames"], [])
    def test_parser(self):
        row = parse_file(ROOT / "corpus/02_World/Tables/gravewater_toll.md")
        self.assertEqual(len(row["tableRows"]), 6); self.assertTrue(row["rubricGate"])
    def test_prompt_chain(self):
        self.assertEqual(len(TEMPLATES), 10); self.assertIn("validator", chain())
        result = render("director", {"scene_packet":"x","campaign_state":"y","quest":"z","hidden_count":1})
        self.assertTrue(result["ok"])
        self.assertFalse(render("director", {})["ok"])
    def test_router_trigger(self):
        self.assertTrue(route(DEMO_GRAPH, "toll_gate", seed=7)["path"])
        fired = evaluate({"clocks": {"heat": 6, "toxicity": 3}})
        self.assertEqual(len(fired), 3)
    def test_indexes_orchestrator(self):
        self.assertEqual(indexes()["draft"], 15)
        self.assertIn("bundle", plan(3))
        self.assertIn("AGENTS.md", prompt("audit", "locations"))

if __name__ == "__main__":
    unittest.main()
