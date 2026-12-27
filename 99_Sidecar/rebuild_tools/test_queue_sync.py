import unittest
from pathlib import Path

from queue_sync import missing_numbers, parse_queue, payloads

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = """# Queue

19. [x] Promotion execution. Done at Dave direction, 23 promoted.
32. [x] Python scene director. Done, long record with detail here.
32. [x] Python scene director. Done, short.
71. [ ] Quest branch promotion decision. Blocked on Dave call.
79. [ ] Live loop playtest transcript. Run three scenes.
"""


class QueueSyncTests(unittest.TestCase):
    def test_parse_dedupes_and_statuses(self):
        rows = parse_queue(SAMPLE)
        self.assertEqual([r["item_number"] for r in rows], [19, 32, 71, 79])
        self.assertEqual([r["status"] for r in rows],
                         ["done", "done", "blocked", "open"])
        self.assertEqual(rows[0]["title"], "Promotion execution")
        self.assertIn("long record", rows[1]["detail"])

    def test_payloads_start_and_override(self):
        out = payloads(SAMPLE, start=32, overrides={79: "done"})
        self.assertEqual([p["item_number"] for p in out], [32, 71, 79])
        self.assertEqual(out[-1]["status"], "done")
        for payload in out:
            self.assertNotIn("body", payload)
            self.assertLessEqual(len(payload["title"]), 200)
            self.assertLessEqual(len(payload["note"]), 2000)

    def test_missing_numbers(self):
        self.assertEqual(missing_numbers(SAMPLE, [19, 32]), [71, 79])
        self.assertEqual(missing_numbers(SAMPLE, [19, 32, 71, 79]), [])

    def test_live_queue_contiguous(self):
        text = (ROOT / "build-queue.md").read_text()
        rows = parse_queue(text)
        numbers = [r["item_number"] for r in rows]
        self.assertEqual(numbers, list(range(1, max(numbers) + 1)))
        self.assertGreaterEqual(max(numbers), 83)
        past_seed = payloads(text, start=19)
        self.assertEqual(past_seed[0]["item_number"], 19)
        blocked = [p["item_number"] for p in past_seed
                   if p["status"] == "blocked"]
        self.assertNotIn(71, blocked)


if __name__ == "__main__":
    unittest.main()
