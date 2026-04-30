from __future__ import annotations

from pathlib import Path
from typing import Any

import frontmatter


def load_markdown(path: Path) -> tuple[dict[str, Any], str]:
    """Load a Markdown file and return its YAML frontmatter and body."""

    post = frontmatter.loads(path.read_text(encoding="utf-8"))
    return dict(post.metadata), post.content


def save_markdown(path: Path, metadata: dict[str, Any], content: str) -> None:
    """Write a Markdown file with YAML frontmatter."""

    path.parent.mkdir(parents=True, exist_ok=True)
    post = frontmatter.Post(content.rstrip() + "\n", **metadata)
    path.write_text(frontmatter.dumps(post).rstrip() + "\n", encoding="utf-8")


def update_frontmatter(path: Path, updates: dict[str, Any]) -> None:
    """Apply shallow frontmatter updates while preserving the Markdown body."""

    metadata, content = load_markdown(path)
    metadata.update(updates)
    save_markdown(path, metadata, content)


def append_to_frontmatter_list(path: Path, key: str, value: Any) -> None:
    """Append a value to a list-valued frontmatter key if it is not already present."""

    metadata, content = load_markdown(path)
    existing = metadata.get(key, [])

    if existing is None:
        existing = []

    if not isinstance(existing, list):
        raise TypeError(f"{path}: frontmatter key {key!r} is not a list.")

    if value not in existing:
        existing.append(value)

    metadata[key] = existing
    save_markdown(path, metadata, content)
