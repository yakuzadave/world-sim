import copy, json, tempfile, unittest
from pathlib import Path
from quest_branches import load_graphs, validate_all, validate_graph
from story_router import route

class QuestBranchesTest(unittest.TestCase):
    def test_thirteen_graphs_validate(self):
        graphs, errors = validate_all()
        self.assertEqual(len(graphs), 18)
        self.assertEqual(errors, [])

    def test_unweighed_ash_ready_promoted(self):
        graph = load_graphs()["the_unweighed_ash"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")

    def test_unweighed_ash_standing_escalation(self):
        graph = load_graphs()["the_unweighed_ash"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.bone_dust_reclaimers": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")

    def test_cold_safe_receipt_ready_promoted(self):
        graph = load_graphs()["the_cold_safe_receipt"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        check = graph["nodes"][graph["start"]]["check"]
        # Modifier 2 against difficulty 12 keeps clean_win reachable
        # on a roll of 20, margin exactly 10, unlike item 94 graphs.
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)

    def test_cold_safe_receipt_standing_escalation(self):
        graph = load_graphs()["the_cold_safe_receipt"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.white_tile_houses": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_mournlight_manifest_ready_promoted(self):
        graph = load_graphs()["the_mournlight_manifest"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"], "quest.the_mournlight_manifest")
        check = graph["nodes"][graph["start"]]["check"]
        # Modifier 2 against difficulty 12 keeps clean_win reachable
        # on a roll of 20, margin exactly 10, same line as item 108.
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_mournlight_manifest_standing_escalation(self):
        graph = load_graphs()["the_mournlight_manifest"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.gravewater_kin": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_short_ration_verse_ready_promoted(self):
        graph = load_graphs()["the_short_ration_verse"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"], "quest.the_short_ration_verse")
        check = graph["nodes"][graph["start"]]["check"]
        # Modifier 2 against difficulty 12 keeps clean_win reachable
        # on a roll of 20, margin exactly 10, same line as item 108.
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_short_ration_verse_standing_escalation(self):
        graph = load_graphs()["the_short_ration_verse"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.chain_choir": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_hand_that_prayed_twice_ready_promoted(self):
        graph = load_graphs()["the_hand_that_prayed_twice"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"],
                         "quest.the_hand_that_prayed_twice")
        check = graph["nodes"][graph["start"]]["check"]
        # Modifier 2 against difficulty 12 keeps clean_win reachable
        # on a roll of 20, margin exactly 10, same line as item 108.
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_hand_that_prayed_twice_standing_escalation(self):
        graph = load_graphs()["the_hand_that_prayed_twice"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing":
                     {"faction.sepulcher_of_recovered_hands": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_wet_confession_ready_promoted(self):
        graph = load_graphs()["the_wet_confession"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"], "quest.the_wet_confession")
        check = graph["nodes"][graph["start"]]["check"]
        # Modifier 2 against difficulty 12 keeps clean_win reachable
        # on a roll of 20, margin exactly 10, same line as item 108.
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_wet_confession_standing_escalation(self):
        graph = load_graphs()["the_wet_confession"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.free_coil_union": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_ninth_bell_count_ready_promoted(self):
        graph = load_graphs()["the_ninth_bell_count"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"], "quest.the_ninth_bell_count")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_ninth_bell_count_standing_escalation(self):
        graph = load_graphs()["the_ninth_bell_count"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.free_coil_union": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_gate_book_names_ready_promoted(self):
        graph = load_graphs()["the_gate_book_names"]
        self.assertEqual(graph["status"], "ready")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"], {"bespoke": True, "voyage": True})
        self.assertEqual(graph["promoted"], "2026-12-31")
        self.assertEqual(graph["questId"], "quest.the_gate_book_names")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_gate_book_names_standing_escalation(self):
        graph = load_graphs()["the_gate_book_names"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {"faction.bone_dust_reclaimers": 1},
                 "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["standing"] = {}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_second_soft_glove_draft_bespoke(self):
        graph = load_graphs()["the_second_soft_glove"]
        self.assertEqual(graph["status"], "draft")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"],
                         {"bespoke": True, "voyage": False})
        self.assertNotIn("promoted", graph)
        self.assertEqual(graph["questId"],
                         "quest.the_second_soft_glove")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_second_soft_glove_stamina_escalation(self):
        graph = load_graphs()["the_second_soft_glove"]
        state = {"clocks": {"heat": 0, "toxicity": 0}, "discoveredIds": [],
                 "standing": {}, "resources": {"stamina": 2}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["resources"] = {"stamina": 1}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_settling_seals_draft_bespoke(self):
        graph = load_graphs()["the_settling_seals"]
        self.assertEqual(graph["status"], "draft")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"],
                         {"bespoke": True, "voyage": False})
        self.assertNotIn("promoted", graph)
        self.assertEqual(graph["questId"],
                         "quest.the_settling_seals")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_settling_seals_fact_escalation(self):
        graph = load_graphs()["the_settling_seals"]
        state = {"clocks": {"heat": 0, "toxicity": 0},
                 "discoveredIds": ["fact.hollow_support_hab.hidden"],
                 "standing": {}, "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["discoveredIds"] = []
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_each_graph_routes_to_terminal(self):
        for name, graph in load_graphs().items():
            result = route(graph["nodes"], graph["start"], seed=7)
            self.assertIn(result["finalNode"], graph["nodes"], name)
            self.assertIn("text", graph["nodes"][result["finalNode"]], name)

    def test_ready_graph_validates(self):
        graph = copy.deepcopy(load_graphs()["bribery_ledger"])
        graph["status"] = "ready"
        graph["promoted"] = "2026-12-27"
        graph["export"] = {"bespoke": True, "voyage": True}
        self.assertEqual(validate_graph("bribery_ledger", graph), [])

    def test_lifecycle_inconsistencies_error(self):
        base = copy.deepcopy(load_graphs()["bribery_ledger"])
        base["status"] = "draft"
        base.pop("promoted", None)
        base["export"] = {"bespoke": True, "voyage": True}
        cases = []
        graph = copy.deepcopy(base)
        graph["export"]["voyage"] = True
        cases.append(graph)
        graph = copy.deepcopy(base)
        graph["status"] = "ready"
        graph.pop("promoted", None)
        graph["export"] = {"bespoke": True, "voyage": True}
        cases.append(graph)
        graph = copy.deepcopy(base)
        graph["status"] = "archived"
        cases.append(graph)
        graph = copy.deepcopy(base)
        graph["id"] = "quest.bribery_ledger"
        cases.append(graph)
        for graph in cases:
            self.assertTrue(validate_graph("bribery_ledger", graph))

    def test_promote_graph_dry_then_real_temp_corpus(self):
        import promote as promote_module
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            branch = root / "06_Campaigns" / "QuestBranches"
            branch.mkdir(parents=True)
            graph = copy.deepcopy(load_graphs()["bribery_ledger"])
            graph["status"] = "draft"
            graph.pop("promoted", None)
            graph["export"] = {"bespoke": True, "voyage": True}
            path = branch / "bribery_ledger.json"
            path.write_text(json.dumps(graph, indent=2) + "\n")
            original = promote_module.CORPUS
            promote_module.CORPUS = root
            try:
                dry = promote_module.promote(
                    ["quest_branch.bribery_ledger", "quest_branch.absent"],
                    date="2026-12-27", dry_run=True)
                self.assertEqual(dry["missing"], ["quest_branch.absent"])
                self.assertEqual(dry["promoted"][0]["kind"], "quest_branch")
                self.assertFalse(dry["promoted"][0]["promoted"])
                self.assertEqual(
                    json.loads(path.read_text())["status"], "draft")
                real = promote_module.promote(
                    ["quest_branch.bribery_ledger"], date="2026-12-27")
                self.assertTrue(real["promoted"][0]["promoted"])
                promoted = json.loads(path.read_text())
                self.assertEqual(promoted["status"], "ready")
                self.assertEqual(promoted["promoted"], "2026-12-27")
                self.assertEqual(promoted["origin"], "claude_draft")
                self.assertTrue(promoted["export"]["voyage"])
                self.assertTrue(promoted["export"]["bespoke"])
                self.assertEqual(
                    validate_graph("bribery_ledger", promoted), [])
                again = promote_module.promote(
                    ["quest_branch.bribery_ledger"], date="2026-12-27")
                self.assertTrue(again["promoted"][0]["alreadyReady"])
            finally:
                promote_module.CORPUS = original

    def test_stamped_tag_row_draft_bespoke(self):
        graph = load_graphs()["the_stamped_tag_row"]
        self.assertEqual(graph["status"], "draft")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"],
                         {"bespoke": True, "voyage": False})
        self.assertNotIn("promoted", graph)
        self.assertEqual(graph["questId"],
                         "quest.the_stamped_tag_row")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_stamped_tag_row_fact_escalation(self):
        graph = load_graphs()["the_stamped_tag_row"]
        state = {"clocks": {"heat": 0, "toxicity": 0},
                 "discoveredIds": ["fact.bone_filter_fields.hidden"],
                 "standing": {}, "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["discoveredIds"] = []
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_sealed_writ_box_draft_bespoke(self):
        graph = load_graphs()["the_sealed_writ_box"]
        self.assertEqual(graph["status"], "draft")
        self.assertEqual(graph["origin"], "claude_draft")
        self.assertEqual(graph["export"],
                         {"bespoke": True, "voyage": False})
        self.assertNotIn("promoted", graph)
        self.assertEqual(graph["questId"],
                         "quest.the_sealed_writ_box")
        check = graph["nodes"][graph["start"]]["check"]
        self.assertEqual(20 + check["modifier"] - check["difficulty"], 10)
        result = route(graph["nodes"], graph["start"], seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_sealed_writ_box_morale_escalation(self):
        graph = load_graphs()["the_sealed_writ_box"]
        state = {"clocks": {"heat": 0, "toxicity": 0},
                 "discoveredIds": [], "standing": {},
                 "resources": {"morale": 2}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")
        state["resources"] = {"morale": 1}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "costly_win")

    def test_conditional_escalation(self):
        graph = load_graphs()["privilege_bypass"]
        state = {"clocks": {"heat": 3, "toxicity": 0}, "discoveredIds": [],
                 "standing": {}, "resources": {}}
        result = route(graph["nodes"], "setback", state, seed=7)
        self.assertEqual(result["finalNode"], "escalation")

if __name__ == "__main__":
    unittest.main()
