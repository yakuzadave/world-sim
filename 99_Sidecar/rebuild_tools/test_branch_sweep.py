import unittest

from branch_sweep import (armed_state, audit_all_graphs, audit_graph, census_graph, conditional_census, chain_five_scenario_state, chain_four_scenario_state, chain_scenario_state,
                          clock_start_state, describe_condition,
                          face_counts, face_counts_for, render_chain_five_report, render_chain_four_report, render_chain_report,
                          render_clean_win_audit_report, render_clock_report, render_conditional_census_report,
                          render_fact_chain_report, render_modifier3_report, render_resource_chain_report,
                          render_standing_repeat_pair_report,
                          render_report,
                          render_sensitivity_report, sensitivity_graph,
                          sweep_all, sweep_all_clock_starts,
                          sweep_all_sensitivity, sweep_chain, sweep_chain_five, sweep_chain_four, sweep_modifier3,
                          sweep_clock_starts, sweep_fact_chain, sweep_graph, sweep_resource_chain,
                          sweep_standing_repeat_pairs, standing_repeat_pairs,
                          fact_gated_graphs, resource_gated_graphs)
from quest_branches import load_graphs


class BranchSweepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_all(range(1000))
        cls.graphs = load_graphs()

    def test_twelve_graphs_zero_errors_counts_sum_to_seeds(self):
        self.assertEqual(self.sweep["graphs"], 18)
        self.assertEqual(self.sweep["errors"], [])
        for result in self.sweep["results"].values():
            for label in ("baseline", "armed"):
                self.assertEqual(sum(result[label]["counts"].values()), 1000)

    def test_face_counts_sum_to_twenty(self):
        for graph in self.graphs.values():
            self.assertEqual(sum(face_counts(graph).values()), 20)

    def test_clean_win_reachable_in_formerly_blocked_graphs(self):
        for name in ("forged_debts", "privilege_bypass"):
            result = self.sweep["results"][name]
            self.assertEqual(result["faces"].get("strong_success", 0), 1)
            self.assertNotIn("clean_win", result["baseline"]["unreached"])
            self.assertNotIn("clean_win", result["armed"]["unreached"])

    def test_escalation_baseline_only_privilege_bypass(self):
        for name, result in self.sweep["results"].items():
            if name == "privilege_bypass":
                self.assertGreater(result["baseline"]["counts"]["escalation"], 0)
            else:
                self.assertIn("escalation", result["baseline"]["unreached"])

    def test_armed_escalation_takes_failure_share_every_graph(self):
        for result in self.sweep["results"].values():
            self.assertGreater(result["armed"]["counts"]["escalation"], 0)
            self.assertNotIn("escalation", result["armed"]["unreached"])

    def test_empirical_shares_track_face_counts(self):
        for result in self.sweep["results"].values():
            faces = result["faces"]
            armed = result["armed"]["counts"]
            self.assertAlmostEqual(armed["clean_win"] / 1000,
                                   faces.get("strong_success", 0) / 20, delta=0.03)
            self.assertAlmostEqual(armed["escalation"] / 1000,
                                   faces["failure"] / 20, delta=0.03)

    def test_armed_state_satisfies_each_condition_kind(self):
        state = armed_state(self.graphs["bribery_ledger"])
        self.assertIn("fact.kel_the_unsigned", state["discoveredIds"])
        state = armed_state(self.graphs["the_unweighed_ash"])
        self.assertEqual(state["standing"]["faction.bone_dust_reclaimers"], 1)
        state = armed_state(self.graphs["managed_water"])
        self.assertEqual(state["resources"]["focus"], 2)
        state = armed_state(self.graphs["furnace_negligence"])
        self.assertEqual(state["clocks"]["toxicity"], 3)

    def test_report_draft_and_names_unreachable(self):
        report = render_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("clean_win is structurally unreachable", report)
        self.assertNotIn("\u2014", report)

    def test_describe_condition_all_kinds(self):
        self.assertIn("heat at least 3", describe_condition(
            {"kind": "clock_at_least", "clock": "heat", "value": 3}))
        self.assertIn("discovered", describe_condition(
            {"kind": "fact_discovered", "factId": "fact.x"}))
        self.assertIn("standing", describe_condition(
            {"kind": "standing_at_least", "factionId": "faction.x", "value": 1}))
        self.assertIn("resource focus", describe_condition(
            {"kind": "resource_at_least", "resource": "focus", "value": 2}))

    def test_small_seed_sweep(self):
        result = sweep_graph(self.graphs["bribery_ledger"], range(10))
        self.assertEqual(result["seeds"], 10)
        self.assertEqual(sum(result["baseline"]["counts"].values()), 10)


class ClockStartSweepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_all_clock_starts(range(1000))
        cls.graphs = load_graphs()

    def test_nine_cells_per_graph_counts_sum_to_seeds(self):
        self.assertEqual(self.sweep["graphs"], 18)
        self.assertEqual(self.sweep["errors"], [])
        for result in self.sweep["results"].values():
            self.assertEqual(len(result["cells"]), 9)
            for cell in result["cells"].values():
                self.assertEqual(sum(cell["counts"].values()), 1000)
                self.assertEqual(sum(cell["finalClocks"].values()), 1000)

    def test_crisis_share_zero_every_cell(self):
        for result in self.sweep["results"].values():
            for cell in result["cells"].values():
                self.assertEqual(cell["crisisResets"], 0)
                self.assertEqual(cell["crisisShare"], 0)
                self.assertEqual(cell["thresholdsFired"], {})

    def test_clock_conditional_graphs_arm_on_own_clock_only(self):
        furnace = self.sweep["results"]["furnace_negligence"]["cells"]
        for cell in furnace.values():
            if cell["toxicity"] >= 3:
                self.assertEqual(cell["counts"]["escalation"],
                                 cell["clockAdvances"])
                self.assertGreater(cell["counts"]["escalation"], 0)
            else:
                self.assertEqual(cell["counts"]["escalation"], 0)
        privilege = self.sweep["results"]["privilege_bypass"]["cells"]
        for cell in privilege.values():
            if cell["heat"] >= 3:
                self.assertEqual(cell["counts"]["escalation"],
                                 cell["clockAdvances"])
                self.assertGreater(cell["counts"]["escalation"], 0)
            else:
                self.assertEqual(cell["counts"]["escalation"], 0)

    def test_other_five_graphs_escalation_zero_all_starts(self):
        for name, result in self.sweep["results"].items():
            if name in ("furnace_negligence", "privilege_bypass"):
                continue
            for cell in result["cells"].values():
                self.assertEqual(cell["counts"]["escalation"], 0)
                self.assertGreater(cell["clockAdvances"], 0)

    def test_start_three_and_six_identical_terminals(self):
        for result in self.sweep["results"].values():
            cells = result["cells"]
            self.assertEqual(cells["heat3_toxicity3"]["counts"],
                             cells["heat6_toxicity6"]["counts"])

    def test_crisis_counter_fires_at_start_nine(self):
        result = sweep_clock_starts(self.graphs["privilege_bypass"],
                                    range(1000), starts=(9,))
        cell = result["cells"]["heat9_toxicity9"]
        self.assertGreater(cell["crisisResets"], 0)
        self.assertEqual(cell["crisisResets"], cell["clockAdvances"])
        self.assertAlmostEqual(cell["crisisShare"],
                               cell["crisisResets"] / 1000)
        self.assertTrue(any("heat 6" in key
                            for key in cell["finalClocks"]))

    def test_clock_start_state_bounds(self):
        state = clock_start_state(3, 6)
        self.assertEqual(state["clocks"], {"heat": 3, "toxicity": 6})
        self.assertEqual(state["discoveredIds"], [])
        for bad in (-1, 11, 1.5, "3"):
            with self.assertRaises(ValueError):
                clock_start_state(bad, 0)

    def test_clock_report_draft_and_findings(self):
        report = render_clock_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("Crisis reset share is 0 in all 162 cells", report)
        self.assertNotIn("\u2014", report)


class SensitivitySweepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_all_sensitivity(range(1000))
        cls.graphs = load_graphs()

    def test_twelve_graphs_zero_errors_faces_sum_to_twenty(self):
        self.assertEqual(self.sweep["graphs"], 18)
        self.assertEqual(self.sweep["errors"], [])
        for result in self.sweep["results"].values():
            for data in result["options"].values():
                self.assertEqual(sum(data["faces"].values()), 20)

    def test_modifier_and_difficulty_levers_face_identical(self):
        for result in self.sweep["results"].values():
            self.assertEqual(
                result["options"]["modifier_plus_1"]["faces"],
                result["options"]["difficulty_minus_1"]["faces"])

    def test_success_faces_ten_current_plus_one_plus_two(self):
        for result in self.sweep["results"].values():
            for option in ("current", "modifier_plus_1",
                           "difficulty_minus_1", "shift_plus_2"):
                self.assertEqual(
                    result["options"][option]["faces"]["success"], 10)

    def test_blocked_graphs_plus_one_and_plus_two_faces(self):
        for name in ("forged_debts", "privilege_bypass"):
            options = self.sweep["results"][name]["options"]
            self.assertEqual(options["current"]["faces"],
                             {"strong_success": 1, "success": 10,
                              "failure": 9})
            self.assertEqual(options["modifier_plus_1"]["faces"],
                             {"strong_success": 2, "success": 10,
                              "failure": 8})
            self.assertEqual(options["shift_plus_2"]["faces"],
                             {"strong_success": 3, "success": 10,
                              "failure": 7})

    def test_no_graph_remains_blocked_after_modifier_fix(self):
        for result in self.sweep["results"].values():
            self.assertNotIn("routedBaseline", result)

    def test_unblocked_graphs_have_no_routed_variant(self):
        for name, result in self.sweep["results"].items():
            if name not in ("forged_debts", "privilege_bypass"):
                self.assertNotIn("routedBaseline", result)

    def test_face_counts_for_floor_line(self):
        self.assertEqual(face_counts_for(2, 12),
                         {"strong_success": 1, "success": 10,
                          "failure": 9})
        self.assertEqual(face_counts_for(1, 12)["strong_success"], 0)

    def test_sensitivity_does_not_mutate_graph(self):
        graph = self.graphs["forged_debts"]
        before = [node["check"]["modifier"]
                  for node in graph["nodes"].values() if "check" in node]
        sensitivity_graph(graph, range(10))
        after = [node["check"]["modifier"]
                 for node in graph["nodes"].values() if "check" in node]
        self.assertEqual(before, after)

    def test_sensitivity_report_draft_and_options(self):
        report = render_sensitivity_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("Options for Dave, proposal only", report)
        self.assertIn("face identical levers", report)
        self.assertNotIn("\u2014", report)

    def test_chain_counts_sum_to_seeds(self):
        sweep = sweep_chain(range(200), graphs=self.graphs)
        self.assertEqual(sweep["chain"], ["bribery_ledger",
                                          "privilege_bypass",
                                          "forged_debts"])
        for result in sweep["scenarios"].values():
            self.assertEqual(sum(result["combinations"].values()), 200)
            self.assertEqual(result["distinctCombinations"],
                             len(result["combinations"]))
            self.assertLessEqual(result["distinctCombinations"], 27)
            for quest in result["perQuest"]:
                self.assertEqual(sum(quest["counts"].values()), 200)
            self.assertTrue(result["standingPreserved"])
            self.assertTrue(result["factsPreserved"])

    def test_chain_clock_carry_creates_middle_escalation(self):
        sweep = sweep_chain(range(1000), graphs=self.graphs)
        base = sweep["scenarios"]["baseline"]
        clock = sweep["scenarios"]["clock_carry"]
        # Alone at heat 1 the middle graph never escalates. In the
        # chain it escalates only after a first quest failure, and
        # one carried heat point frees it from that dependency.
        self.assertEqual(
            sweep["controls"]["secondAloneBaseline"]["counts"]
            ["escalation"], 0)
        self.assertGreater(
            base["metrics"]["secondEscalationAfterFirstFailure"], 0)
        self.assertEqual(
            base["metrics"]["secondEscalationWithoutFirstFailure"], 0)
        self.assertGreater(
            clock["metrics"]["secondEscalationWithoutFirstFailure"], 0)
        self.assertGreater(clock["distinctCombinations"],
                           base["distinctCombinations"])

    def test_chain_standing_carry_arms_third_quest(self):
        sweep = sweep_chain(range(1000), graphs=self.graphs)
        base = sweep["scenarios"]["baseline"]
        standing = sweep["scenarios"]["standing_carry"]
        armed = sweep["scenarios"]["all_armed"]
        self.assertEqual(base["metrics"]["thirdEscalation"], 0)
        self.assertGreater(standing["metrics"]["thirdEscalation"], 0)
        self.assertGreater(standing["distinctCombinations"],
                           base["distinctCombinations"])
        # Armed, every terminal of every quest appears.
        for quest in armed["perQuest"]:
            for count in quest["counts"].values():
                self.assertGreater(count, 0)
        self.assertGreater(armed["distinctCombinations"],
                           standing["distinctCombinations"])

    def test_chain_scenario_state_is_fresh_and_validated(self):
        state = chain_scenario_state("all_armed")
        state["clocks"]["heat"] = 9
        self.assertEqual(
            chain_scenario_state("all_armed")["clocks"]["heat"], 2)
        with self.assertRaises(ValueError):
            chain_scenario_state("nope")
        with self.assertRaises(ValueError):
            sweep_chain(range(2), graphs=self.graphs,
                        chain=("bribery_ledger", "forged_debts"))
        with self.assertRaises(ValueError):
            sweep_chain(range(2), graphs=self.graphs,
                        chain=("bribery_ledger", "privilege_bypass",
                               "nope"))

    def test_chain_four_counts_and_second_clock(self):
        sweep = sweep_chain_four(range(1000), graphs=self.graphs)
        self.assertEqual(sweep["chain"][-1], "furnace_negligence")
        for result in sweep["scenarios"].values():
            self.assertEqual(sum(result["combinations"].values()), 1000)
            self.assertLessEqual(result["distinctCombinations"], 81)
            self.assertEqual(sum(result["finalToxicity"].values()), 1000)
            self.assertTrue(result["standingPreserved"])
            self.assertTrue(result["factsPreserved"])
        base = sweep["scenarios"]["baseline"]
        clock = sweep["scenarios"]["clock_carry"]
        # Toxicity starts at 0, so the fourth quest cannot escalate
        # at baseline. Carried toxicity 2 frees its full failure
        # share, and heat carry does the same for quest two.
        self.assertEqual(base["perQuest"][3]["counts"]["escalation"], 0)
        self.assertEqual(
            sweep["controls"]["fourthAloneBaseline"]["counts"]
            ["escalation"], 0)
        self.assertEqual(clock["perQuest"][3]["counts"]["escalation"],
                         clock["failures"][3])
        self.assertEqual(clock["perQuest"][1]["counts"]["escalation"],
                         clock["failures"][1])
        self.assertGreater(clock["distinctCombinations"],
                           base["distinctCombinations"])

    def test_chain_four_missing_priced_by_faces(self):
        sweep = sweep_chain_four(range(10000), graphs=self.graphs)
        armed = sweep["scenarios"]["all_armed"]
        self.assertEqual(armed["distinctCombinations"]
                         + len(sweep["missingAllArmed"]), 81)
        for missing in sweep["missingAllArmed"]:
            self.assertGreater(missing["expectedCount"], 0)
            self.assertLessEqual(missing["expectedCount"], 1.25)
            self.assertGreaterEqual(
                missing["combination"].count("clean_win"), 3)
        with self.assertRaises(ValueError):
            chain_four_scenario_state("nope")
        with self.assertRaises(ValueError):
            sweep_chain_four(range(2), graphs=self.graphs,
                             chain=("bribery_ledger", "forged_debts",
                                    "furnace_negligence"))

    def test_chain_four_report_draft(self):
        sweep = sweep_chain_four(range(1000), graphs=self.graphs)
        report = render_chain_four_report(sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("furnace_negligence", report)
        self.assertIn("sampling rarity, not dead", report)
        self.assertNotIn("\u2014", report)

    def test_chain_five_counts_and_resource_gate(self):
        sweep = sweep_chain_five(range(1000), graphs=self.graphs)
        self.assertEqual(sweep["chain"][-1], "managed_water")
        for result in sweep["scenarios"].values():
            self.assertEqual(sum(result["combinations"].values()), 1000)
            self.assertLessEqual(result["distinctCombinations"], 243)
            self.assertTrue(result["standingPreserved"])
            self.assertTrue(result["factsPreserved"])
            self.assertTrue(result["resourcesPreserved"])
        base = sweep["scenarios"]["baseline"]
        resource = sweep["scenarios"]["resource_carry"]
        # No focus carried in, so the fifth quest cannot escalate
        # at baseline, alone or chained. Focus 2 frees its full
        # failure share and touches nothing earlier.
        self.assertEqual(base["perQuest"][4]["counts"]["escalation"], 0)
        self.assertEqual(
            sweep["controls"]["fifthAloneBaseline"]["counts"]
            ["escalation"], 0)
        self.assertEqual(resource["perQuest"][4]["counts"]["escalation"],
                         resource["failures"][4])
        self.assertEqual(resource["perQuest"][1]["counts"],
                         base["perQuest"][1]["counts"])
        self.assertGreater(resource["distinctCombinations"],
                           base["distinctCombinations"])

    def test_chain_five_missing_priced_by_faces(self):
        sweep = sweep_chain_five(range(10000), graphs=self.graphs)
        armed = sweep["scenarios"]["all_armed"]
        self.assertEqual(armed["distinctCombinations"]
                         + len(sweep["missingAllArmed"]), 243)
        for missing in sweep["missingAllArmed"]:
            self.assertGreater(missing["expectedCount"], 0)
            self.assertLessEqual(missing["expectedCount"], 1.25)
        with self.assertRaises(ValueError):
            chain_five_scenario_state("nope")
        with self.assertRaises(ValueError):
            sweep_chain_five(range(2), graphs=self.graphs,
                             chain=("bribery_ledger", "forged_debts",
                                    "furnace_negligence",
                                    "managed_water"))

    def test_chain_five_report_draft(self):
        sweep = sweep_chain_five(range(1000), graphs=self.graphs)
        report = render_chain_five_report(sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("managed_water", report)
        self.assertIn("sampling rarity, not dead", report)
        self.assertNotIn("\u2014", report)

    def test_chain_report_draft_and_carry_findings(self):
        sweep = sweep_chain(range(1000), graphs=self.graphs)
        report = render_chain_report(sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("bribery_ledger then privilege_bypass then "
                      "forged_debts", report)
        self.assertIn("chain product, not a graph property", report)
        self.assertIn("only endogenous", report)
        self.assertNotIn("\u2014", report)


if __name__ == "__main__":
    unittest.main()


class Modifier3VerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_modifier3(range(10000))

    def test_verified_both_graphs_modifier_3(self):
        self.assertEqual(self.sweep["graphs"], 18)
        self.assertEqual(self.sweep["errors"], [])
        self.assertTrue(self.sweep["verified"])
        self.assertEqual(sorted(self.sweep["results"]),
                         ["forged_debts", "privilege_bypass"])
        for result in self.sweep["results"].values():
            self.assertEqual(result["modifier"], 3)
            self.assertEqual(result["difficulty"], 13)
            self.assertEqual(result["faces"],
                             {"strong_success": 1, "success": 10,
                              "failure": 9})
            self.assertEqual(result["counterfactualFaces"],
                             {"strong_success": 0, "success": 10,
                              "failure": 10})

    def test_clean_win_share_near_expected_counterfactual_zero(self):
        for result in self.sweep["results"].values():
            self.assertEqual(result["baseline"]["clean_win"], 509)
            self.assertEqual(result["armed"]["clean_win"], 509)
            self.assertEqual(result["cleanWinShare"], 0.0509)
            self.assertEqual(result["expectedCleanWinShare"], 0.05)
            self.assertEqual(result["firstCleanWinSeed"], 5)
            self.assertEqual(
                result["counterfactualBaseline"]["clean_win"], 0)
            for label in ("baseline", "armed",
                          "counterfactualBaseline"):
                self.assertEqual(sum(result[label].values()), 10000)

    def test_baseline_shapes_differ_by_conditional(self):
        forged = self.sweep["results"]["forged_debts"]
        privilege = self.sweep["results"]["privilege_bypass"]
        self.assertEqual(forged["baseline"]["escalation"], 0)
        self.assertEqual(forged["armed"]["escalation"], 4551)
        self.assertEqual(privilege["baseline"],
                         privilege["armed"])

    def test_modifier3_report_draft_and_findings(self):
        report = render_modifier3_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("clean_win lands 509", report)
        self.assertIn("counterfactual on the same", report)
        self.assertNotIn("\u2014", report)


class CleanWinAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = audit_all_graphs(range(10000))

    def test_all_thirteen_graphs_verified_no_unreachable(self):
        self.assertEqual(self.audit["graphs"], 18)
        self.assertEqual(self.audit["errors"], [])
        self.assertTrue(self.audit["verified"])
        self.assertEqual(self.audit["unreachableTerminals"], 0)
        self.assertEqual(self.audit["faceTotals"],
                         {"strong_success": 22, "success": 180,
                          "failure": 158})
        for result in self.audit["results"].values():
            self.assertEqual(result["unreachable"], [])
            self.assertGreater(result["faces"]["strong_success"], 0)
            self.assertEqual(result["faces"]["success"], 10)
            self.assertGreater(result["baseline"]["clean_win"], 0)
            self.assertGreater(result["armed"]["escalation"], 0)
            for label in ("baseline", "armed"):
                self.assertEqual(sum(result[label].values()), 10000)

    def test_clean_win_rolls_by_graph_shape(self):
        results = self.audit["results"]
        self.assertEqual(results["bribery_ledger"]["cleanWinRolls"],
                         [19, 20])
        self.assertEqual(results["forged_debts"]["cleanWinRolls"], [20])
        self.assertEqual(
            results["the_wet_confession"]["cleanWinRolls"], [20])
        self.assertEqual(results["privilege_bypass"]["baseline"],
                         results["privilege_bypass"]["armed"])

    def test_dead_terminal_and_zero_strong_faces_error(self):
        import copy
        graph = copy.deepcopy(load_graphs()["bribery_ledger"])
        graph["nodes"]["orphan_end"] = {"text": "No band leads here."}
        for node in graph["nodes"].values():
            if "check" in node:
                node["check"]["modifier"] = 0
                node["check"]["difficulty"] = 20
        result = audit_graph(graph, range(100))
        self.assertIn("clean_win", result["unreachable"])
        self.assertIn("orphan_end", result["unreachable"])
        self.assertTrue(any("zero strong faces" in e
                            for e in result["errors"]))

    def test_clean_win_audit_report_draft_and_findings(self):
        report = render_clean_win_audit_report(self.audit)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("No unreachable terminal", report)
        self.assertIn("strong 22, success 180, failure 158", report)
        self.assertNotIn("\u2014", report)


class ConditionalCensusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.census = conditional_census(range(10000))

    def test_kind_census_counts(self):
        self.assertEqual(self.census["graphs"], 18)
        self.assertEqual(self.census["conditionals"], 18)
        self.assertEqual(self.census["errors"], [])
        self.assertTrue(self.census["verified"])
        by_kind = self.census["byKind"]
        self.assertEqual(by_kind["standing_at_least"]["conditionals"], 9)
        self.assertEqual(len(by_kind["standing_at_least"]["targets"]), 7)
        self.assertEqual(by_kind["clock_at_least"]["conditionals"], 2)
        self.assertEqual(by_kind["fact_discovered"]["conditionals"], 4)
        self.assertEqual(by_kind["resource_at_least"]["conditionals"], 3)
        self.assertEqual(
            by_kind["standing_at_least"]["targetCounts"]
            ["faction.bone_dust_reclaimers at least 1"], 2)
        self.assertEqual(
            by_kind["standing_at_least"]["targetCounts"]
            ["faction.free_coil_union at least 1"], 2)

    def test_armed_shares_and_self_armed(self):
        self.assertEqual(self.census["selfArmed"], ["privilege_bypass"])
        for name, result in self.census["results"].items():
            self.assertEqual(len(result["conditionals"]), 1, name)
            self.assertEqual(result["conditionals"][0]["node"], "setback")
            self.assertEqual(result["conditionals"][0]["next"],
                             "escalation")
            self.assertEqual(
                result["baseline"]["clean_win"],
                result["armed"]["clean_win"], name)
            self.assertEqual(
                result["escalationGain"],
                result["baseline"]["costly_win"]
                - result["armed"]["costly_win"], name)
            self.assertIn(result["armedEscalationShare"],
                          (0.4075, 0.4551), name)
            self.assertIn(result["expectedArmedShare"], (0.4, 0.45), name)
        privilege = self.census["results"]["privilege_bypass"]
        self.assertEqual(privilege["baseline"]["escalation"], 4551)
        self.assertEqual(privilege["escalationGain"], 0)
        managed = self.census["results"]["managed_water"]
        self.assertEqual(managed["kinds"], ["resource_at_least"])
        self.assertEqual(managed["armed"]["escalation"], 4075)

    def test_census_report_draft_and_findings(self):
        report = render_conditional_census_report(self.census)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("standing_at_least: 9 conditionals on 9 graphs",
                      report)
        self.assertIn("resource_at_least: 3 conditionals on 3 graphs",
                      report)
        self.assertIn("One graph self arms at baseline", report)
        self.assertNotIn("\u2014", report)
        self.assertNotIn("--", report.split("---", 2)[-1])


class StandingRepeatPairTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_standing_repeat_pairs(range(10000))

    def test_repeat_pairs_discovered(self):
        self.assertEqual(self.sweep["pairs"], 2)
        self.assertEqual(self.sweep["errors"], [])
        self.assertTrue(self.sweep["verified"])
        results = self.sweep["results"]
        self.assertEqual(
            results["faction.bone_dust_reclaimers"]["chain"],
            ["the_gate_book_names", "the_unweighed_ash"])
        self.assertEqual(
            results["faction.free_coil_union"]["chain"],
            ["the_ninth_bell_count", "the_wet_confession"])
        pairs = standing_repeat_pairs(load_graphs())
        self.assertEqual([p["value"] for p in pairs], [1, 1])

    def test_one_gain_prices_both_graphs(self):
        for faction, result in self.sweep["results"].items():
            self.assertEqual(result["failureShares"], [0.45, 0.45],
                             faction)
            self.assertEqual(
                result["expected"]["escalationsPerChain"], 0.9)
            self.assertEqual(
                result["expected"]["singleGraphEscalations"], 0.45)
            self.assertEqual(
                result["expected"]["atLeastOneShare"], 0.6975)
            self.assertEqual(result["expected"]["bothShare"], 0.2025)
            base = result["scenarios"]["baseline"]
            gain = result["scenarios"]["standing_gain"]
            self.assertEqual(base["totalEscalations"], 0, faction)
            self.assertEqual(base["distinctCombinations"], 4, faction)
            self.assertEqual(gain["distinctCombinations"], 9, faction)
            self.assertEqual(gain["totalEscalations"], 9067, faction)
            self.assertEqual(gain["escalationsPerChain"], 0.9067)
            self.assertEqual(gain["atLeastOneEscalation"], 7022)
            self.assertEqual(gain["bothEscalation"], 2045)
            self.assertTrue(base["standingPreserved"])
            self.assertTrue(gain["standingPreserved"])
            for index in range(2):
                base_counts = base["perQuest"][index]["counts"]
                gain_counts = gain["perQuest"][index]["counts"]
                self.assertEqual(base_counts["clean_win"],
                                 gain_counts["clean_win"])
                self.assertEqual(
                    gain_counts["escalation"],
                    base_counts["costly_win"]
                    - gain_counts["costly_win"])

    def test_clock_price_differs_by_pair(self):
        bone = self.sweep["results"][
            "faction.bone_dust_reclaimers"]["scenarios"][
                "standing_gain"]["finalClocks"]
        coil = self.sweep["results"][
            "faction.free_coil_union"]["scenarios"][
                "standing_gain"]["finalClocks"]
        self.assertEqual(bone["heat 3 toxicity 1"], 2045)
        self.assertNotIn("heat 4 toxicity 0", bone)
        self.assertEqual(coil["heat 4 toxicity 0"], 2045)

    def test_report_draft_and_findings(self):
        report = render_standing_repeat_pair_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("9067 escalations over 10000 chains", report)
        self.assertIn("doubles the return", report)
        self.assertIn("shared roll stream", report)
        self.assertNotIn("\u2014", report)
        self.assertNotIn("--", report.split("---", 2)[-1])


class ResourceChainTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_resource_chain(range(10000))

    def test_resource_gates_discovered(self):
        self.assertEqual(self.sweep["errors"], [])
        self.assertTrue(self.sweep["verified"])
        self.assertEqual(self.sweep["chain"],
                         ["managed_water", "the_sealed_writ_box",
                          "the_second_soft_glove"])
        self.assertEqual(
            [(r["resource"], r["value"]) for r in self.sweep["gates"]],
            [("focus", 2), ("morale", 2), ("stamina", 2)])
        self.assertEqual(self.sweep["failureShares"], [0.4, 0.45, 0.45])
        rows = resource_gated_graphs(load_graphs())
        self.assertEqual(len(rows), 3)

    def test_gate_priced_scenario_by_scenario(self):
        scenarios = self.sweep["scenarios"]
        self.assertEqual(
            list(scenarios),
            ["baseline", "below_threshold", "focus_only",
             "morale_only", "stamina_only", "all_resources"])
        self.assertEqual(scenarios["baseline"]["totalEscalations"], 0)
        self.assertEqual(
            scenarios["below_threshold"]["totalEscalations"], 0)
        self.assertEqual(
            scenarios["below_threshold"]["perQuest"],
            scenarios["baseline"]["perQuest"])
        self.assertEqual(scenarios["focus_only"]["totalEscalations"],
                         4075)
        self.assertEqual(scenarios["morale_only"]["totalEscalations"],
                         4516)
        self.assertEqual(scenarios["stamina_only"]["totalEscalations"],
                         4445)
        full = scenarios["all_resources"]
        self.assertEqual(full["totalEscalations"], 13036)
        self.assertEqual(full["escalationsPerChain"], 1.3036)
        self.assertEqual(full["expected"]["escalationsPerChain"], 1.3)
        self.assertEqual(full["expected"]["atLeastOneShare"], 0.8185)
        self.assertEqual(full["expected"]["bothShare"], 0.081)
        self.assertEqual(full["atLeastOneEscalation"], 8205)
        self.assertEqual(full["bothEscalation"], 807)
        self.assertEqual(full["distinctCombinations"], 27)
        for scenario in scenarios.values():
            self.assertTrue(scenario["resourcesPreserved"])
            self.assertEqual(scenario["finalClocks"],
                             scenarios["baseline"]["finalClocks"])

    def test_report_draft_and_findings(self):
        report = render_resource_chain_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("13036 escalations over 10000 chains", report)
        self.assertIn("cliff, not a slope", report)
        self.assertIn("no repeat discount", report)
        self.assertNotIn("\u2014", report)
        self.assertNotIn("--", report.split("---", 2)[-1])


class FactChainTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sweep = sweep_fact_chain(range(10000))

    def test_fact_gates_discovered(self):
        self.assertEqual(self.sweep["errors"], [])
        self.assertTrue(self.sweep["verified"])
        self.assertEqual(
            self.sweep["chain"],
            ["bribery_ledger", "succession_voices",
             "the_settling_seals", "the_stamped_tag_row"])
        self.assertEqual(
            [r["factId"] for r in self.sweep["gates"]],
            ["fact.kel_the_unsigned", "fact.anselm_twice_heard",
             "fact.hollow_support_hab.hidden",
             "fact.bone_filter_fields.hidden"])
        self.assertEqual(self.sweep["failureShares"],
                         [0.4, 0.4, 0.45, 0.45])
        self.assertEqual(len(fact_gated_graphs(load_graphs())), 4)

    def test_suspected_buys_nothing_and_chain_priced(self):
        scenarios = self.sweep["scenarios"]
        self.assertEqual(
            list(scenarios),
            ["baseline", "all_suspected", "bribery_ledger_only",
             "succession_voices_only", "the_settling_seals_only",
             "the_stamped_tag_row_only", "all_discovered"])
        self.assertEqual(scenarios["baseline"]["totalEscalations"], 0)
        self.assertEqual(
            scenarios["all_suspected"]["totalEscalations"], 0)
        self.assertEqual(scenarios["all_suspected"]["perQuest"],
                         scenarios["baseline"]["perQuest"])
        self.assertEqual(
            scenarios["bribery_ledger_only"]["totalEscalations"],
            4075)
        self.assertEqual(
            scenarios["succession_voices_only"]["totalEscalations"],
            3986)
        self.assertEqual(
            scenarios["the_settling_seals_only"]["totalEscalations"],
            4445)
        self.assertEqual(
            scenarios["the_stamped_tag_row_only"]["totalEscalations"],
            4534)
        full = scenarios["all_discovered"]
        self.assertEqual(full["totalEscalations"], 17040)
        self.assertEqual(full["escalationsPerChain"], 1.704)
        self.assertEqual(full["expected"]["escalationsPerChain"], 1.7)
        self.assertEqual(full["expected"]["atLeastOneShare"], 0.8911)
        self.assertEqual(full["expected"]["allShare"], 0.0324)
        self.assertEqual(full["atLeastOneEscalation"], 8953)
        self.assertEqual(full["allEscalation"], 353)
        self.assertEqual(full["distinctCombinations"], 79)
        for scenario in scenarios.values():
            self.assertTrue(scenario["factsPreserved"])
            self.assertEqual(scenario["finalClocks"],
                             scenarios["baseline"]["finalClocks"])

    def test_report_draft_and_findings(self):
        report = render_fact_chain_report(self.sweep)
        self.assertIn("status: draft", report)
        self.assertIn("origin: claude_draft", report)
        self.assertIn("17040 escalations over 10000 chains", report)
        self.assertIn("Suspicion buys nothing", report)
        self.assertIn("no repeat discount", report)
        self.assertNotIn("\u2014", report)
        self.assertNotIn("--", report.split("---", 2)[-1])
