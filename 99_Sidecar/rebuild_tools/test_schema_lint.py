"""Tests for schema_lint paired optional fields, item 65."""
import tempfile
import unittest
from pathlib import Path

import schema_lint


def write_item(root, name, extra):
    path = Path(root) / f"{name}.md"
    fence = "-" * 3
    path.write_text(
        f"{fence}\nid: item.{name}\ntype: item\nname: {name}\n{extra}{fence}\n\nBody.\n"
    )
    return path


class PairedFactionFields(unittest.TestCase):
    def lint_one(self, extra):
        with tempfile.TemporaryDirectory() as tmp:
            write_item(tmp, "sample", extra)
            return schema_lint.lint(tmp)

    def test_both_absent_is_clean(self):
        result = self.lint_one("")
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["emptyFields"], {})

    def test_both_filled_is_clean(self):
        result = self.lint_one(
            "faction: '[[Free Coil Union]]'\nfactionId: faction.free_coil_union\n"
        )
        self.assertEqual(result["errors"], [])

    def test_both_empty_errors(self):
        result = self.lint_one("faction: ''\nfactionId: ''\n")
        self.assertEqual(len(result["errors"]), 1)
        self.assertIn("paired faction factionId", result["errors"][0])

    def test_half_filled_errors(self):
        result = self.lint_one("faction: '[[Free Coil Union]]'\n")
        self.assertEqual(len(result["errors"]), 1)

    def test_id_alone_is_clean(self):
        result = self.lint_one("factionId: faction.free_coil_union\n")
        self.assertEqual(result["errors"], [])

    def test_real_corpus_has_no_empty_faction_fields(self):
        result = schema_lint.lint()
        self.assertEqual(result["errors"], [])
        self.assertNotIn("faction", result["emptyFields"])
        self.assertNotIn("factionId", result["emptyFields"])


if __name__ == "__main__":
    unittest.main()
