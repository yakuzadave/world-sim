from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import re

from .frontmatter_io import load_markdown


EXCLUDED_DIRS = {
    ".agents",
    ".claude",
    ".clinerules",
    ".copilot",
    ".cursor",
    ".github",
    ".obsidian",
    ".vscode",
    ".windsurf",
    "99_Sidecar",
    "08_Templates",
}
WIKILINK_RE = re.compile(r"!?(?:\[\[)([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


@dataclass
class VaultObject:
    path: Path
    metadata: dict[str, Any]
    content: str

    @property
    def id(self) -> str | None:
        value = self.metadata.get("id")
        return value if isinstance(value, str) else None

    @property
    def type(self) -> str | None:
        value = self.metadata.get("type")
        return value if isinstance(value, str) else None

    @property
    def name(self) -> str | None:
        value = self.metadata.get("name")
        return value if isinstance(value, str) else None

    @property
    def outbound_links(self) -> list[str]:
        return extract_wikilinks(self.content)


@dataclass
class VaultIndex:
    root: Path
    objects: list[VaultObject] = field(default_factory=list)
    by_id: dict[str, VaultObject] = field(default_factory=dict)
    by_name: dict[str, list[VaultObject]] = field(default_factory=dict)
    by_type: dict[str, list[VaultObject]] = field(default_factory=dict)
    by_type_name: dict[tuple[str, str],
                       VaultObject] = field(default_factory=dict)
    duplicate_ids: list[tuple[str, Path, Path]] = field(default_factory=list)
    duplicate_type_names: list[tuple[str, str, Path, Path]] = field(
        default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def build(self) -> "VaultIndex":
        self.root = self.root.resolve()
        self.objects.clear()
        self.by_id.clear()
        self.by_name.clear()
        self.by_type.clear()
        self.by_type_name.clear()
        self.duplicate_ids.clear()
        self.duplicate_type_names.clear()
        self.warnings.clear()

        for path in sorted(self.root.rglob("*.md")):
            if any(part in EXCLUDED_DIRS for part in path.parts):
                continue

            metadata, content = load_markdown(path)

            if not metadata:
                continue

            obj = VaultObject(path=path, metadata=metadata, content=content)
            self.objects.append(obj)

            object_id = metadata.get("id")
            object_type = metadata.get("type")
            name = metadata.get("name")

            if isinstance(object_id, str):
                if object_id in self.by_id:
                    self.duplicate_ids.append(
                        (object_id, self.by_id[object_id].path, path))
                else:
                    self.by_id[object_id] = obj

            if isinstance(name, str):
                self.by_name.setdefault(name, []).append(obj)

            if isinstance(object_type, str):
                self.by_type.setdefault(object_type, []).append(obj)

            if isinstance(object_type, str) and isinstance(name, str):
                key = (object_type, name)
                if key in self.by_type_name:
                    self.duplicate_type_names.append(
                        (object_type, name, self.by_type_name[key].path, path)
                    )
                else:
                    self.by_type_name[key] = obj

        for name, objects in self.by_name.items():
            types = sorted({obj.type or "<missing>" for obj in objects})
            if len(objects) > 1 and len(types) > 1:
                self.warnings.append(
                    f"Duplicate display name {name!r} appears across types: {', '.join(types)}"
                )

        return self

    def find_by_name(self, name: str) -> list[VaultObject]:
        return list(self.by_name.get(name, []))

    def find_one(self, object_type: str, name: str) -> VaultObject:
        matches = [obj for obj in self.by_type.get(
            object_type, []) if obj.name == name]
        if not matches:
            raise KeyError(
                f"No {object_type!r} object named {name!r} in {self.root}")
        if len(matches) > 1:
            paths = ", ".join(str(obj.path) for obj in matches)
            raise ValueError(
                f"Multiple {object_type!r} objects named {name!r}: {paths}")
        return matches[0]


def extract_wikilinks(content: str) -> list[str]:
    links: list[str] = []
    for match in WIKILINK_RE.finditer(content):
        target = match.group(1).strip()
        if target and target not in links:
            links.append(target)
    return links
