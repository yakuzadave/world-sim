"""Tests for the human play packets, queue items 105, 113, 125, 134, 140, 147, 154, 161, 167, and 174."""
import unittest

from corpus_loader import by_id
from human_play_packet import branch_lines, build_packet, hidden_truths, table_rows
from quest_branches import load_graphs


class HumanPlayPacketTest(unittest.TestCase):
    def test_packet_sections_present(self):
        text = build_packet()
        for heading in ("## How to run it", "## Scene packet, visible only",
                        "## Check record, fill by hand", "## Oracle table:",
                        "## Branch graph printout, GM only",
                        "## Event log, fill by hand", "## Feedback"):
            self.assertIn(heading, text)

    def test_draft_bespoke_frontmatter(self):
        text = build_packet()
        self.assertIn("status: draft", text)
        self.assertIn("origin: claude_draft", text)
        self.assertIn("voyage: false", text)

    def test_no_hidden_truth_leaks(self):
        objects = by_id()
        quest = objects["quest.bribery_ledger"]
        held = [objects[quest["locationId"]], objects[quest["clientId"]]]
        text = build_packet()
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)
        self.assertIn("count only, truth not printed", text)

    def test_branch_printout_covers_all_nodes(self):
        graph = {g["questId"]: g for g in load_graphs().values()}["quest.bribery_ledger"]
        text = "\n".join(branch_lines(graph))
        for node_id in graph["nodes"]:
            self.assertIn(node_id, text)
        self.assertIn("clock heat plus 1", text)

    def test_oracle_rows_six(self):
        rows = table_rows(by_id()["table.redmarket_rumor"])
        self.assertEqual([r[0] for r in rows], ["1", "2", "3", "4", "5", "6"])

    def test_unknown_quest_rejected(self):
        with self.assertRaises(ValueError):
            build_packet("quest.no_such_quest")

    def test_packet_two_cold_safe_receipt(self):
        text = build_packet(
            "quest.the_cold_safe_receipt", "table.redmarket_rumor",
            packet_id="vantarum.synthesis.human_play_packet_two_53",
            name="Human Play Packet Two", item=113,
            received="2026-12-29",
            focus=["Clean win edge: roll of 20, margin exactly 10."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_two_53", text)
        self.assertIn("# Human Play Packet Two", text)
        self.assertIn("Queue item 113", text)
        self.assertIn("## What this packet tests", text)
        self.assertIn("read_the_drawer", text)
        self.assertIn("standing_at_least", text)
        self.assertIn("clock heat plus 1", text)
        objects = by_id()
        quest = objects["quest.the_cold_safe_receipt"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_three_mournlight_manifest(self):
        text = build_packet(
            "quest.the_mournlight_manifest", "table.gravewater_rumor",
            packet_id="vantarum.synthesis.human_play_packet_three_56",
            name="Human Play Packet Three", item=125,
            received="2026-12-29",
            focus=["Gravewater Kin conditional: standing at least 1."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_three_56", text)
        self.assertIn("# Human Play Packet Three", text)
        self.assertIn("Queue item 125", text)
        self.assertIn("count_the_notches", text)
        self.assertIn("faction.gravewater_kin", text)
        self.assertIn("standing_at_least", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Gravewater Rumor Table", text)
        objects = by_id()
        quest = objects["quest.the_mournlight_manifest"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_four_hand_that_prayed_twice(self):
        text = build_packet(
            "quest.the_hand_that_prayed_twice", "table.spireline_rumor",
            packet_id="vantarum.synthesis.human_play_packet_four_59",
            name="Human Play Packet Four", item=134,
            received="2026-12-30",
            focus=["Sepulcher conditional: standing at least 1."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_four_59", text)
        self.assertIn("# Human Play Packet Four", text)
        self.assertIn("Queue item 134", text)
        self.assertIn("count_the_prayer", text)
        self.assertIn("faction.sepulcher_of_recovered_hands", text)
        self.assertIn("standing_at_least", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Spireline Rumor Table", text)
        self.assertIn("status ready", text)
        objects = by_id()
        quest = objects["quest.the_hand_that_prayed_twice"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_five_forged_debts(self):
        text = build_packet(
            "quest.forged_debts", "table.redmarket_rumor",
            packet_id="vantarum.synthesis.human_play_packet_five_61",
            name="Human Play Packet Five", item=140,
            received="2026-12-30",
            focus=["Guild conditional: standing at least 1."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_five_61", text)
        self.assertIn("# Human Play Packet Five", text)
        self.assertIn("Queue item 140", text)
        self.assertIn("audit_forgery", text)
        self.assertIn("faction.guild_of_stamped_mercy", text)
        self.assertIn("standing_at_least", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Redmarket Rumor Table", text)
        self.assertIn("status ready", text)
        self.assertIn("1d20 plus 3 against difficulty 13", text)
        objects = by_id()
        quest = objects["quest.forged_debts"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_six_furnace_negligence(self):
        text = build_packet(
            "quest.furnace_negligence", "table.furnace_belt_rumor",
            packet_id="vantarum.synthesis.human_play_packet_six_64",
            name="Human Play Packet Six", item=147,
            received="2026-12-31",
            focus=["Toxicity conditional: escalation at toxicity 3."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_six_64", text)
        self.assertIn("# Human Play Packet Six", text)
        self.assertIn("Queue item 147", text)
        self.assertIn("copy_pressure_map", text)
        self.assertIn("clock_at_least", text)
        self.assertIn("clock toxicity plus 1", text)
        self.assertIn("Furnace Belt Rumor Table", text)
        self.assertIn("status ready", text)
        self.assertIn("1d20 plus 3 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.furnace_negligence"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_seven_gate_book_names(self):
        text = build_packet(
            "quest.the_gate_book_names", "table.sintered_barrens_rumor",
            packet_id="vantarum.synthesis.human_play_packet_seven_67",
            name="Human Play Packet Seven", item=154,
            received="2026-12-31",
            focus=["Bone Dust conditional: standing at least 1."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_seven_67", text)
        self.assertIn("# Human Play Packet Seven", text)
        self.assertIn("Queue item 154", text)
        self.assertIn("vouch_the_queue", text)
        self.assertIn("faction.bone_dust_reclaimers", text)
        self.assertIn("standing_at_least", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Sintered Barrens Rumor Table", text)
        self.assertIn("status ready", text)
        self.assertIn("1d20 plus 2 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.the_gate_book_names"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_eight_second_soft_glove(self):
        text = build_packet(
            "quest.the_second_soft_glove", "table.spireline_rumor",
            packet_id="vantarum.synthesis.human_play_packet_eight_70",
            name="Human Play Packet Eight", item=161,
            received="2026-12-31",
            focus=["Stamina conditional: escalation at stamina 2."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_eight_70", text)
        self.assertIn("# Human Play Packet Eight", text)
        self.assertIn("Queue item 161", text)
        self.assertIn("work_the_stands", text)
        self.assertIn("resource_at_least", text)
        self.assertIn("stamina", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Spireline Rumor Table", text)
        self.assertIn("status draft", text)
        self.assertIn("1d20 plus 2 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.the_second_soft_glove"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_nine_settling_seals(self):
        text = build_packet(
            "quest.the_settling_seals", "table.brownout_spire_rumor",
            packet_id="vantarum.synthesis.human_play_packet_nine_72",
            name="Human Play Packet Nine", item=167,
            received="2027-01-01",
            focus=["Fact conditional: escalation if fact discovered."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_nine_72", text)
        self.assertIn("# Human Play Packet Nine", text)
        self.assertIn("Queue item 167", text)
        self.assertIn("measure_the_landings", text)
        self.assertIn("fact_discovered", text)
        self.assertIn("fact.hollow_support_hab.hidden", text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Brownout Spire Rumor Table", text)
        self.assertIn("status draft", text)
        self.assertIn("1d20 plus 2 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.the_settling_seals"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)

    def test_packet_ten_stamped_tag_row(self):
        text = build_packet(
            "quest.the_stamped_tag_row", "table.sintered_barrens_rumor",
            packet_id="vantarum.synthesis.human_play_packet_ten_75",
            name="Human Play Packet Ten", item=174,
            received="2027-01-01",
            focus=["Fact conditional: escalation if fact discovered."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_ten_75", text)
        self.assertIn("# Human Play Packet Ten", text)
        self.assertIn("Queue item 174", text)
        self.assertIn("count_the_tag_row", text)
        self.assertIn("fact_discovered", text)
        self.assertIn("fact.bone_filter_fields.hidden", text)
        self.assertIn("clock toxicity plus 1", text)
        self.assertIn("Sintered Barrens Rumor Table", text)
        self.assertIn("status draft", text)
        self.assertIn("1d20 plus 2 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.the_stamped_tag_row"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)


    def test_packet_eleven_sealed_writ_box(self):
        text = build_packet(
            "quest.the_sealed_writ_box", "table.furnace_belt_rumor",
            packet_id="vantarum.synthesis.human_play_packet_eleven_78",
            name="Human Play Packet Eleven", item=181,
            received="2027-01-02",
            focus=["Resource conditional: escalation if morale at least 2."])
        self.assertIn("id: vantarum.synthesis.human_play_packet_eleven_78", text)
        self.assertIn("# Human Play Packet Eleven", text)
        self.assertIn("Queue item 181", text)
        self.assertIn("count_the_writ_boxes", text)
        self.assertIn("resource_at_least", text)
        self.assertIn('"morale"', text)
        self.assertIn("clock heat plus 1", text)
        self.assertIn("Furnace Belt Rumor Table", text)
        self.assertIn("status draft", text)
        self.assertIn("1d20 plus 2 against difficulty 12", text)
        objects = by_id()
        quest = objects["quest.the_sealed_writ_box"]
        held = [quest, objects[quest["locationId"]],
                objects[quest["clientId"]]]
        for truth in hidden_truths(held):
            self.assertNotIn(truth, text)


    def test_unknown_table_rejected(self):
        with self.assertRaises(ValueError):
            build_packet(table_id="table.no_such_table")

    def test_other_quest_packet_builds(self):
        text = build_packet("quest.forged_debts")
        self.assertIn("quest.forged_debts", text)
        self.assertIn("## Branch graph printout, GM only", text)


if __name__ == "__main__":
    unittest.main()
