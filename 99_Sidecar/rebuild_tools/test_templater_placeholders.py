"""Reusable Templater placeholders, Dave direction 2027-01-02.

Includes with scoped params, suggester choices, cursor markers, and
trim tags render headlessly through templater_py, still with no
arbitrary JavaScript and unknown placeholders failing by name.
"""
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "corpus" / "08_Templates"


class PlaceholderTests(unittest.TestCase):
    def engine(self, variables=None, template_path=None):
        from templater_py import TemplaterPy
        return TemplaterPy("Sample Name", variables or {},
                           today=date(2027, 1, 2),
                           template_path=template_path)

    def test_include_params_are_scoped(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "snippets").mkdir()
            (base / "snippets" / "greet.md").write_text(
                "Hello <% tp.frontmatter.who %>\n")
            engine = self.engine({"who": "outer"},
                                 template_path=base / "Main.md")
            out = engine.render(
                '<% tp.file.include("[[snippets/greet]]", {who: "inner"}) %>'
                " / <% tp.frontmatter.who %>")
            self.assertEqual(out, "Hello inner / outer")

    def test_include_cycle_and_missing_raise_by_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "loop.md").write_text('<% tp.file.include("[[loop]]") %>')
            engine = self.engine(template_path=base / "Main.md")
            with self.assertRaisesRegex(ValueError, "include cycle"):
                engine.render('<% tp.file.include("[[loop]]") %>')
            with self.assertRaisesRegex(ValueError, "include not found"):
                engine.render('<% tp.file.include("[[nope]]") %>')

    def test_suggester_default_choice_and_invalid(self):
        expr = ('<% tp.system.suggester(["draft", "ready"], '
                '["draft", "ready"], false, "status") %>')
        self.assertEqual(self.engine().render(expr), "draft")
        self.assertEqual(
            self.engine({"status": "ready"}).render(expr), "ready")
        with self.assertRaisesRegex(ValueError, "choice not in list"):
            self.engine({"status": "canon"}).render(expr)

    def test_cursor_and_trim_tags(self):
        engine = self.engine()
        out = engine.render("a  \n<%- tp.file.cursor() -%>  \n b")
        self.assertEqual(out, "ab")
        self.assertEqual(engine.cursor_position, 1)

    def test_unknown_placeholder_fails_loudly(self):
        with self.assertRaisesRegex(ValueError, "tp.nope"):
            self.engine().render("<% tp.nope() %>")

    def test_all_templates_render_and_converted_use_snippets(self):
        templates = sorted(TEMPLATES.glob("*.md"))
        self.assertEqual(len(templates), 37)
        for path in templates:
            with self.subTest(template=path.name):
                out = self.engine(template_path=path).render(
                    path.read_text())
                self.assertNotIn("<%", out)
        for name in ("Quest", "Location", "Faction", "NPC"):
            text = (TEMPLATES / f"{name}.md").read_text()
            self.assertIn("snippets/front-matter-header", text)
            self.assertIn("snippets/hidden-info", text)
            out = self.engine(
                template_path=TEMPLATES / f"{name}.md").render(text)
            self.assertIn("status: draft", out)

    def test_new_object_stays_draft_through_snippets(self):
        import new_object
        result = new_object.create(
            "quest", "Placeholder Probe", dry_run=True,
            variables={"status": "ready"})
        self.assertIn("status: draft", result["preview"])


if __name__ == "__main__":
    unittest.main()
