"""Tests for terminal effects in quest chain, item 114.

Dry run only: the proposal flag previews item 97 effects on a
copied state beside the committed chain. Effects land nowhere
until Dave approves item 97.
"""
import copy
import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import quest_chain
from campaign_state import new_state
from quest_branches import load_graphs
from quest_chain import main, run_quest_chain
from terminal_effects import PROPOSED


class QuestChainTerminalEffectsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graphs = load_graphs()

    def step(self, name, seed):
        return {"graph": self.graphs[name], "seed": seed}

    def test_flag_off_reports_no_preview(self):
        chained = run_quest_chain(
            [self.step("bribery_ledger", 7),
             self.step("managed_water", 7)])
        proposal = chained["terminalEffectsProposal"]
        self.assertEqual(proposal["enabled"], False)
        self.assertEqual(proposal["landed"], False)
        self.assertEqual(proposal["quests"], [])
        self.assertIsNone(proposal["previewFinal"])
        self.assertIsNone(proposal["previewValid"])

    def test_flag_on_leaves_committed_chain_identical(self):
        steps = [self.step("bribery_ledger", 1),
                 self.step("privilege_bypass", 1)]
        state = new_state()
        state["clocks"] = {"heat": 1, "toxicity": 0}
        off = run_quest_chain(steps, state=copy.deepcopy(state))
        on = run_quest_chain(steps, state=copy.deepcopy(state),
                             terminal_effects_proposal=True)
        self.assertEqual(on["quests"], off["quests"])
        self.assertEqual(on["eventIds"], off["eventIds"])
        self.assertEqual(on["state"], off["state"])
        self.assertEqual(on["state"]["clocks"],
                         {"heat": 3, "toxicity": 0})
        self.assertEqual(on["state"]["debts"], [])
        self.assertEqual(on["state"]["factionStanding"], {})
        self.assertFalse(any("proposal" in event_id
                             for event_id
                             in on["state"]["eventLog"]))

    def test_preview_compounds_clocks_and_thresholds(self):
        state = new_state()
        state["clocks"] = {"heat": 1, "toxicity": 0}
        chained = run_quest_chain(
            [self.step("bribery_ledger", 1),
             self.step("privilege_bypass", 1)],
            state=state, terminal_effects_proposal=True)
        proposal = chained["terminalEffectsProposal"]
        self.assertEqual(proposal["enabled"], True)
        self.assertEqual(proposal["landed"], False)
        self.assertEqual(proposal["previewValid"], True)
        first, second = proposal["quests"]
        self.assertEqual(first["previewFinalNode"], "costly_win")
        self.assertEqual(first["after"]["clocks"]["heat"], 3)
        self.assertEqual(
            [t["threshold"] for t in first["firedThresholds"]],
            [3])
        self.assertEqual(
            first["after"]["suspectedFactIds"],
            ["fact.kel_the_unsigned"])
        self.assertEqual(second["before"], first["after"])
        self.assertEqual(second["previewFinalNode"], "escalation")
        self.assertEqual(second["after"]["clocks"]["heat"], 6)
        self.assertEqual(
            [t["threshold"] for t in second["firedThresholds"]],
            [6])
        final = proposal["previewFinal"]
        self.assertEqual(final["clocks"], {"heat": 6,
                                           "toxicity": 0})
        self.assertEqual(
            final["standing"],
            {"faction.municipal_enclosure": -1})
        self.assertEqual(final["discoveredFactIds"],
                         ["fact.municipal_enclosure"])
        self.assertEqual(state["clocks"], {"heat": 1,
                                           "toxicity": 0})

    def test_preview_standing_arms_next_conditional(self):
        chained = run_quest_chain(
            [self.step("the_cold_safe_receipt", 5),
             self.step("the_cold_safe_receipt", 1)],
            terminal_effects_proposal=True)
        committed = chained["quests"]
        preview = chained["terminalEffectsProposal"]["quests"]
        self.assertEqual(committed[0]["finalNode"], "clean_win")
        self.assertEqual(committed[1]["finalNode"], "costly_win")
        self.assertEqual(preview[0]["previewFinalNode"],
                         "clean_win")
        self.assertEqual(
            preview[0]["after"]["standing"],
            {"faction.white_tile_houses": 1})
        self.assertEqual(preview[1]["previewFinalNode"],
                         "escalation")
        self.assertEqual(preview[1]["committedFinalNode"],
                         "costly_win")
        self.assertEqual(preview[1]["diverged"], True)
        self.assertEqual(chained["state"]["factionStanding"], {})
        self.assertEqual(chained["state"]["debts"], [])

    def test_preview_relief_lands_on_zero_after_branch_clock(self):
        # Forged escalation relieves heat by 1, but the branch
        # clock raised heat first, so the preview relief lands
        # exactly on zero and the floor rule stays moot here.
        state = new_state()
        state["factionStanding"] = {
            "faction.guild_of_stamped_mercy": 1}
        chained = run_quest_chain(
            [self.step("forged_debts", 1),
             self.step("managed_water", 7)],
            state=state, terminal_effects_proposal=True)
        first = chained["terminalEffectsProposal"]["quests"][0]
        self.assertEqual(first["previewFinalNode"], "escalation")
        self.assertEqual(first["valid"], True)
        self.assertEqual(first["after"]["clocks"]["heat"], 0)
        self.assertEqual(len(first["after"]["debts"]), 1)
        self.assertEqual(
            first["after"]["standing"],
            {"faction.guild_of_stamped_mercy": 2})
        self.assertEqual(chained["state"]["debts"], [])
        self.assertEqual(
            chained["state"]["factionStanding"],
            {"faction.guild_of_stamped_mercy": 1})

    def test_invalid_preview_is_reported_not_landed(self):
        # Synthetic relief on a clean win, where no branch
        # clock raised heat first: the validator rejects the
        # preview terminal and the chain still completes.
        proposed = copy.deepcopy(PROPOSED)
        proposed["bribery_ledger"]["clean_win"] = [
            {"kind": "clock", "clock": "heat", "amount": -1,
             "reason": "synthetic relief at zero"}]
        with patch.object(quest_chain, "PROPOSED", proposed):
            chained = run_quest_chain(
                [self.step("bribery_ledger", 5),
                 self.step("managed_water", 7)],
                terminal_effects_proposal=True)
        proposal = chained["terminalEffectsProposal"]
        first = proposal["quests"][0]
        self.assertEqual(first["previewFinalNode"], "clean_win")
        self.assertEqual(first["valid"], False)
        self.assertTrue(any(
            error["code"] == "clock_out_of_range"
            for error in first["errors"]))
        self.assertEqual(first["after"]["clocks"]["heat"], 0)
        self.assertEqual(proposal["previewValid"], False)
        self.assertEqual(len(chained["quests"]), 2)
        self.assertEqual(chained["state"]["debts"], [])

    def test_unknown_graph_raises_before_any_quest_runs(self):
        graph = copy.deepcopy(self.graphs["bribery_ledger"])
        graph["id"] = "quest_branch.no_such_quest"
        graph["questId"] = "quest.no_such_quest"
        with self.assertRaises(ValueError):
            run_quest_chain(
                [{"graph": graph, "seed": 7},
                 self.step("managed_water", 7)],
                terminal_effects_proposal=True)
        chained = run_quest_chain(
            [{"graph": graph, "seed": 7},
             self.step("managed_water", 7)])
        self.assertEqual(len(chained["quests"]), 2)

    def test_cli_flag_adds_preview_and_keeps_committed(self):
        out = io.StringIO()
        argv = ["quest_chain.py", "--terminal-effects-proposal"]
        with patch("sys.argv", argv):
            with redirect_stdout(out):
                code = main()
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["finalClocks"],
                         {"heat": 3, "toxicity": 0})
        proposal = payload["terminalEffectsProposal"]
        self.assertEqual(proposal["landed"], False)
        self.assertEqual(proposal["previewFinal"]["clocks"],
                         {"heat": 6, "toxicity": 0})
        self.assertFalse(any("proposal" in event_id
                             for event_id in payload["eventLog"]))


if __name__ == "__main__":
    unittest.main()
