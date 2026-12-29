import copy
import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain import main, run_quest_chain


class QuestChainTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graphs = load_graphs()

    def step(self, name, seed):
        return {"graph": self.graphs[name], "seed": seed}

    def test_clock_carries_and_crosses_threshold_in_second_quest(self):
        state = new_state()
        state["clocks"] = {"heat": 1, "toxicity": 0}
        chained = run_quest_chain(
            [self.step("bribery_ledger", 1),
             self.step("privilege_bypass", 1)], state=state)
        first, second = chained["quests"]
        self.assertEqual(first["finalNode"], "costly_win")
        self.assertEqual(first["after"]["clocks"]["heat"], 2)
        self.assertEqual(second["before"], first["after"])
        self.assertEqual(second["finalNode"], "escalation")
        self.assertEqual(second["after"]["clocks"]["heat"], 3)
        self.assertEqual(chained["state"]["clocks"],
                         {"heat": 3, "toxicity": 0})
        self.assertEqual(chained["scenesCommitted"], 4)
        self.assertEqual(chained["repairs"], 0)
        self.assertEqual(state["clocks"]["heat"], 1)

    def test_standing_carries_and_arms_second_quest_conditional(self):
        state = new_state()
        state["factionStanding"] = {
            "faction.bone_dust_reclaimers": 1}
        chained = run_quest_chain(
            [self.step("bribery_ledger", 7),
             self.step("the_unweighed_ash", 1)], state=state)
        first, second = chained["quests"]
        self.assertEqual(first["finalNode"], "costly_win")
        self.assertEqual(second["before"]["standing"],
                         {"faction.bone_dust_reclaimers": 1})
        self.assertEqual(second["finalNode"], "escalation")
        self.assertEqual(second["after"]["clocks"]["toxicity"], 1)
        self.assertEqual(chained["state"]["factionStanding"],
                         {"faction.bone_dust_reclaimers": 1})

    def test_discovered_fact_carries_across_quests(self):
        state = new_state()
        state["discoveredFactIds"] = ["fact.anselm_twice_heard"]
        chained = run_quest_chain(
            [(self.graphs["bribery_ledger"], 7),
             (self.graphs["succession_voices"], 1)], state=state)
        second = chained["quests"][1]
        self.assertEqual(second["before"]["discoveredFactCount"], 1)
        self.assertEqual(second["finalNode"], "escalation")
        self.assertEqual(chained["state"]["discoveredFactIds"],
                         ["fact.anselm_twice_heard"])

    def test_repeated_quest_event_ids_do_not_collide(self):
        chained = run_quest_chain(
            [self.step("bribery_ledger", 7),
             self.step("bribery_ledger", 7)])
        event_ids = chained["eventIds"]
        self.assertEqual(len(event_ids), 4)
        self.assertEqual(len(set(event_ids)), 4)
        self.assertTrue(event_ids[0].endswith(".chain1"))
        self.assertTrue(event_ids[-1].endswith(".chain2"))
        self.assertEqual(chained["state"]["eventLog"], event_ids)
        self.assertEqual(chained["state"]["lastEventId"],
                         event_ids[-1])

    def test_chain_appends_to_existing_event_log(self):
        state = new_state()
        state["eventLog"] = ["event.before_session"]
        state["lastEventId"] = "event.before_session"
        chained = run_quest_chain(
            [self.step("bribery_ledger", 7),
             self.step("managed_water", 7)], state=state)
        self.assertEqual(chained["state"]["eventLog"][0],
                         "event.before_session")
        self.assertEqual(len(chained["state"]["eventLog"]), 5)

    def test_chain_is_deterministic_and_input_untouched(self):
        steps = [self.step("furnace_negligence", 1),
                 self.step("managed_water", 1),
                 self.step("forged_debts", 1)]
        snapshot = copy.deepcopy(steps)
        first = run_quest_chain(steps)
        second = run_quest_chain(steps)
        self.assertEqual(first["quests"], second["quests"])
        self.assertEqual(first["state"], second["state"])
        self.assertEqual(steps, snapshot)
        self.assertEqual(len(first["quests"]), 3)

    def test_malformed_chains_raise(self):
        with self.assertRaises(ValueError):
            run_quest_chain([self.step("bribery_ledger", 7)])
        with self.assertRaises(ValueError):
            run_quest_chain([])
        with self.assertRaises(ValueError):
            run_quest_chain([self.step("bribery_ledger", 7),
                             {"graph": {"questId": "quest.x"}}])
        with self.assertRaises(ValueError):
            run_quest_chain([self.step("bribery_ledger", 7),
                             {"graph": self.graphs["managed_water"],
                              "seed": "7"}])
        with self.assertRaises(ValueError):
            run_quest_chain([self.step("bribery_ledger", 7),
                             "managed_water"])

    def test_cli_default_chain_crosses_to_escalation(self):
        out = io.StringIO()
        with patch("sys.argv", ["quest_chain.py"]):
            with redirect_stdout(out):
                code = main()
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(
            [q["finalNode"] for q in payload["quests"]],
            ["costly_win", "escalation"])
        self.assertEqual(payload["finalClocks"]["heat"], 3)
        self.assertEqual(payload["scenesCommitted"], 4)

    def test_cli_rejects_seed_count_mismatch(self):
        out = io.StringIO()
        with patch("sys.argv",
                   ["quest_chain.py", "--seeds", "1"]):
            with redirect_stdout(out):
                code = main()
        self.assertEqual(code, 1)
        self.assertIn("error", json.loads(out.getvalue()))


if __name__ == "__main__":
    unittest.main()
