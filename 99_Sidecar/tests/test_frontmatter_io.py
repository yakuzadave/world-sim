from pathlib import Path

from vantarum_sidecar.frontmatter_io import append_to_frontmatter_list, load_markdown, save_markdown


def test_frontmatter_round_trip(tmp_path: Path) -> None:
    path = tmp_path / "Note.md"
    save_markdown(
        path,
        {"id": "config.test", "type": "config",
            "name": "Test", "tags": ["vantarum/config"]},
        "# Test\n",
    )

    metadata, content = load_markdown(path)

    assert metadata["id"] == "config.test"
    assert content.strip() == "# Test"


def test_append_to_frontmatter_list(tmp_path: Path) -> None:
    path = tmp_path / "Note.md"
    save_markdown(path, {"tags": ["one"]}, "Body\n")

    append_to_frontmatter_list(path, "tags", "two")
    append_to_frontmatter_list(path, "tags", "two")

    metadata, _content = load_markdown(path)
    assert metadata["tags"] == ["one", "two"]
