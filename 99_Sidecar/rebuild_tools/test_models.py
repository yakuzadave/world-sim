import unittest
from models import CorpusObject, Event, CampaignState, RubricScore, Branch
from corpus_loader import load_objects

class ModelTests(unittest.TestCase):
    def test_corpus_models(self):
        for _, post in load_objects():
            obj = CorpusObject(**{k: post.get(k) for k in
                ("id","type","name","status","known","export","tags","origin","formerName")
                if post.get(k) is not None})
            self.assertIn(".", obj.id)
    def test_event_state(self):
        event = Event(kind="clock_change", clockChanges={"heat": 1})
        state = CampaignState(eventLog=[event])
        self.assertEqual(state.clocks["heat"], 0)
        self.assertEqual(state.eventLog[0].validatorStatus, "proposed")
    def test_dataclasses(self):
        score = RubricScore("quest.x", {"schema": 3, "naming": 3})
        self.assertTrue(score.accept); self.assertEqual(score.average, 3)
        self.assertEqual(Branch("next").next_node, "next")

if __name__ == "__main__":
    unittest.main()
