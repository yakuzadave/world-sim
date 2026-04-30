from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

from .frontmatter_io import load_markdown, save_markdown
from .seed_vault import ensure_folders
from .vault_index import VaultIndex


GENERATED_MARKER = "<!-- generated-by: vantarum_sidecar.import_voyage -->"

ImportMode = Literal["create-only", "overwrite", "merge"]

SECTION_TO_TYPE = {
    "resourceSettings": "resource",
    "attributeSettings": "attribute",
    "attributes": "attribute",
    "skills": "skill",
    "abilities": "ability",
    "triggers": "trigger",
    "factions": "faction",
    "realms": "realm",
    "regions": "region",
    "locations": "location",
    "traits": "trait",
    "items": "item",
    "npcs": "npc",
}

TYPE_TO_FOLDER = {
    "resource": "01_Rules/Resources",
    "attribute": "01_Rules/Attributes",
    "skill": "01_Rules/Skills",
    "ability": "01_Rules/Abilities",
    "trigger": "01_Rules/Triggers",
    "faction": "03_Factions",
    "realm": "02_World/Realms",
    "region": "02_World/Regions",
    "location": "02_World/Locations",
    "trait": "05_Player/Traits",
    "item": "05_Player/Items",
    "npc": "04_Characters/NPCs",
}

SETTINGS_SECTIONS = {
    "attributeSettings": ("00_System/Attribute Settings.md", "system.attribute_settings", "Attribute Settings"),
    "combatSettings": ("00_System/Combat Settings.md", "system.combat_settings", "Combat Settings"),
    "itemSettings": ("00_System/Item Settings.md", "system.item_settings", "Item Settings"),
    "skillSettings": ("00_System/Skill Settings.md", "system.skill_settings", "Skill Settings"),
    "locationSettings": ("00_System/Location Settings.md", "system.location_settings", "Location Settings"),
    "storySettings": ("00_System/Story Settings.md", "system.story_settings", "Story Settings"),
    "storyStarts": ("00_System/Story Starts.md", "system.story_starts", "Story Starts"),
    "otherSettings": ("00_System/Other Settings.md", "system.other_settings", "Other Settings"),
    "tipSettings": ("00_System/Tip Settings.md", "system.tip_settings", "Tip Settings"),
    "nameFilterSettings": ("00_System/Name Filter Settings.md", "system.name_filter_settings", "Name Filter Settings"),
    "death": ("00_System/Death Settings.md", "system.death_settings", "Death Settings"),
}

RELATIONSHIP_FIELDS = {
    "realm": ("realm", "realmId", ("realm",)),
    "region": ("region", "regionId", ("region",)),
    "baseLocation": ("baseLocation", "baseLocationId", ("location", "region")),
    "leader": ("leader", "leaderId", ("npc",)),
    "faction": ("faction", "factionId", ("faction",)),
    "location": ("location", "locationId", ("location",)),
    "currentRegion": ("currentRegion", "currentRegionId", ("region",)),
    "campaign": ("campaign", "campaignId", ("campaign",)),
}

LIST_RELATIONSHIP_FIELDS = {
    "factions": ("factions", "factionIds", ("faction",)),
    "conflicts": ("conflicts", "conflictIds", ("faction",)),
}

BASE_NOTE_KEYS = {"id", "type", "name", "status", "known", "export", "tags"}
WIKILINK_RE = re.compile(r"^\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]$")

REVIEW_KNOWN_FIELDS_BY_TYPE = {
    "ability": {
        "bonus",
        "cooldown",
        "description",
        "requirements",
    },
    "trigger": {
        "conditions",
        "effects",
        "recurring",
        "script",
    },
}


@dataclass
class ImportNote:
    path: Path
    metadata: dict[str, Any]
    content: str


@dataclass
class ImportReport:
    source_path: Path | None = None
    mode: str = "create-only"
    created: list[Path] = field(default_factory=list)
    updated: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    unresolved_relationships: list[str] = field(default_factory=list)
    schema_variants: list[str] = field(default_factory=list)
    unsupported_sections: list[str] = field(default_factory=list)
    needs_review: list[Path] = field(default_factory=list)
    suggested_next_edits: list[str] = field(default_factory=list)

    @property
    def changed(self) -> int:
        return len(self.created) + len(self.updated)

    def record_schema_variant(self, variant: str) -> None:
        if variant not in self.schema_variants:
            self.schema_variants.append(variant)

    def record_unsupported_section(self, section: str) -> None:
        if section not in self.unsupported_sections:
            self.unsupported_sections.append(section)

    def record_unresolved_relationship(self, warning: str) -> None:
        self.warnings.append(warning)
        if warning not in self.unresolved_relationships:
            self.unresolved_relationships.append(warning)

    def record_needs_review(self, path: Path) -> None:
        if path not in self.needs_review:
            self.needs_review.append(path)

    def add_suggested_next_edit(self, suggestion: str) -> None:
        if suggestion not in self.suggested_next_edits:
            self.suggested_next_edits.append(suggestion)

    def as_dict(self, vault_root: Path | None = None) -> dict[str, Any]:
        return {
            "sourcePath": _path_text(self.source_path, vault_root),
            "mode": self.mode,
            "counts": {
                "created": len(self.created),
                "updated": len(self.updated),
                "skipped": len(self.skipped),
                "warnings": len(self.warnings),
                "unresolvedRelationships": len(self.unresolved_relationships),
                "schemaVariants": len(self.schema_variants),
                "unsupportedSections": len(self.unsupported_sections),
                "needsReview": len(self.needs_review),
            },
            "created": [_path_text(path, vault_root) for path in self.created],
            "updated": [_path_text(path, vault_root) for path in self.updated],
            "skipped": [_path_text(path, vault_root) for path in self.skipped],
            "warnings": self.warnings,
            "unresolvedRelationships": self.unresolved_relationships,
            "schemaVariants": self.schema_variants,
            "unsupportedSections": self.unsupported_sections,
            "needsReview": [_path_text(path, vault_root) for path in self.needs_review],
            "suggestedNextEdits": self.suggested_next_edits,
        }

    def as_markdown(self, vault_root: Path | None = None) -> str:
        lines = ["# Voyage Import Report", ""]
        lines.append(
            f"Source: `{_path_text(self.source_path, vault_root) or 'unknown'}`")
        lines.append(f"Mode: `{self.mode}`")
        lines.append("")
        lines.append(f"Created: {len(self.created)}")
        lines.append(f"Updated: {len(self.updated)}")
        lines.append(f"Skipped: {len(self.skipped)}")
        lines.append(f"Warnings: {len(self.warnings)}")
        lines.append(
            f"Unresolved relationships: {len(self.unresolved_relationships)}")
        lines.append(f"Schema variants: {len(self.schema_variants)}")
        lines.append(f"Unsupported sections: {len(self.unsupported_sections)}")
        lines.append(f"Needs review: {len(self.needs_review)}")
        for title, paths in (
            ("Created", self.created),
            ("Updated", self.updated),
            ("Skipped", self.skipped),
            ("Notes Requiring Review", self.needs_review),
        ):
            if paths:
                lines.extend(["", f"## {title}", ""])
                lines.extend(
                    f"- `{_path_text(path, vault_root)}`" for path in paths)
        if self.schema_variants:
            lines.extend(["", "## Schema Variants Encountered", ""])
            lines.extend(f"- {variant}" for variant in self.schema_variants)
        if self.unsupported_sections:
            lines.extend(["", "## Sections Not Imported", ""])
            lines.extend(
                f"- `{section}`" for section in self.unsupported_sections)
        if self.unresolved_relationships:
            lines.extend(["", "## Unresolved Relationships", ""])
            lines.extend(
                f"- {warning}" for warning in self.unresolved_relationships)
        if self.warnings:
            lines.extend(["", "## Warnings", ""])
            lines.extend(f"- {warning}" for warning in self.warnings)
        if self.suggested_next_edits:
            lines.extend(["", "## Suggested Next Edits", ""])
            lines.extend(
                f"- {suggestion}" for suggestion in self.suggested_next_edits)
        return "\n".join(lines).rstrip() + "\n"


@dataclass
class NameResolver:
    by_type_name: dict[tuple[str, str],
                       tuple[str, str]] = field(default_factory=dict)
    by_id: dict[str, tuple[str, str]] = field(default_factory=dict)
    path_by_id: dict[str, Path] = field(default_factory=dict)

    def add(self, object_type: str, name: str, object_id: str, path: Path | None = None) -> None:
        if not name or not object_id:
            return
        self.by_type_name.setdefault(
            (object_type, _name_key(name)), (object_id, name))
        self.by_type_name.setdefault(
            (object_type, slugify(name)), (object_id, name))
        self.by_id.setdefault(object_id, (object_type, name))
        if path is not None:
            self.path_by_id.setdefault(object_id, path)

    def resolve(self, object_types: tuple[str, ...], value: Any) -> tuple[str, str] | None:
        text = text_from_value(value)
        if not text:
            return None

        if text in self.by_id:
            object_type, name = self.by_id[text]
            if object_type in object_types:
                return text, name

        key = _name_key(text)
        slug = slugify(text)
        for object_type in object_types:
            if (object_type, key) in self.by_type_name:
                return self.by_type_name[(object_type, key)]
            if (object_type, slug) in self.by_type_name:
                return self.by_type_name[(object_type, slug)]
        return None

    def existing_id(self, object_type: str, name: str) -> str | None:
        resolved = self.resolve((object_type,), name)
        return resolved[0] if resolved else None

    def existing_path(self, object_id: str) -> Path | None:
        return self.path_by_id.get(object_id)


def slugify(value: Any, *, fallback: str = "object") -> str:
    """Create a stable lower_snake slug suitable for Vantarum object IDs."""

    text = str(value or "").strip().lower()
    text = unicodedata.normalize("NFKD", text).encode(
        "ascii", "ignore").decode("ascii")
    text = text.replace("'", "").replace("’", "")
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or fallback


def stable_id(prefix: str, name: Any, used_ids: set[str], explicit_id: str | None = None) -> str:
    if explicit_id and isinstance(explicit_id, str) and "." in explicit_id:
        candidate = explicit_id.strip()
    else:
        candidate = f"{prefix}.{slugify(name)}"

    if candidate not in used_ids:
        used_ids.add(candidate)
        return candidate

    root = candidate
    counter = 2
    while f"{root}_{counter}" in used_ids:
        counter += 1
    candidate = f"{root}_{counter}"
    used_ids.add(candidate)
    return candidate


def import_voyage_json(vault_root: Path, input_path: Path, mode: ImportMode = "create-only") -> ImportReport:
    if mode not in {"create-only", "overwrite", "merge"}:
        raise ValueError(f"Unsupported import mode: {mode!r}")

    vault_root = vault_root.resolve()
    input_path = input_path.resolve()
    ensure_folders(vault_root)
    (vault_root / "06_Campaigns" / "Story Starts").mkdir(parents=True, exist_ok=True)

    data = json.loads(input_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise TypeError(f"{input_path}: expected a JSON object at top level")

    report = ImportReport(source_path=input_path, mode=mode)
    index = VaultIndex(vault_root).build()
    resolver = _build_resolver(index, data)
    used_ids = set(index.by_id)

    handled_sections = set(SECTION_TO_TYPE) | set(SETTINGS_SECTIONS)
    for section in sorted(data):
        if section not in handled_sections:
            report.record_unsupported_section(section)

    notes: list[ImportNote] = []
    for section, object_type in SECTION_TO_TYPE.items():
        section_data = data.get(section)
        if section_data is None:
            continue
        if section == "factions" and isinstance(section_data, list):
            report.record_schema_variant("factions array form")
        if section == "factions" and isinstance(section_data, dict) and any(
            isinstance(value, list) for value in section_data.values()
        ):
            report.record_schema_variant("factions keyed array form")
        if section == "attributeSettings" and _looks_like_settings_only(section_data):
            report.record_schema_variant(
                "attributeSettings settings-only form")
            notes.append(_settings_note(vault_root, section, section_data))
            notes.extend(_attribute_notes_from_settings(
                vault_root, section_data, resolver, used_ids, report))
            continue
        for key, raw in iter_entries(section_data):
            notes.append(
                _object_note(vault_root, object_type, key,
                             raw, resolver, used_ids, report)
            )
        if section == "attributeSettings":
            notes.append(_settings_note(vault_root, section, section_data))

    for section in SETTINGS_SECTIONS:
        if section in SECTION_TO_TYPE:
            continue
        if section in data:
            notes.append(_settings_note(vault_root, section, data[section]))

    for note in notes:
        _write_note(note, mode, report)

    if report.needs_review:
        report.add_suggested_next_edit(
            "Review notes marked `needs_review: true` and normalize legacy ability/trigger fields."
        )
    if report.unresolved_relationships:
        report.add_suggested_next_edit(
            "Resolve missing relationship targets, then rerun import in merge mode."
        )
    if report.schema_variants:
        report.add_suggested_next_edit(
            "Compare schema variants against the source system before promoting imported notes."
        )
    if report.unsupported_sections:
        report.add_suggested_next_edit(
            "Review sections not imported and decide whether they are config notes, lore docs, or intentionally out of scope."
        )

    report_path = vault_root / "09_Exports" / "import_report.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report.as_markdown(vault_root), encoding="utf-8")
    (vault_root / "09_Exports" / "import_report.json").write_text(
        json.dumps(report.as_dict(vault_root), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return report


def iter_entries(section_data: Any) -> list[tuple[str, dict[str, Any]]]:
    if isinstance(section_data, dict):
        entries: list[tuple[str, dict[str, Any]]] = []
        for key, value in section_data.items():
            if isinstance(value, dict):
                entries.append((str(key), dict(value)))
            elif isinstance(value, list) and value and all(isinstance(item, dict) for item in value):
                merged: dict[str, Any] = {}
                for item in value:
                    merged.update(item)
                entries.append((str(key), merged))
            else:
                entries.append((str(key), {"value": value}))
        return entries

    if isinstance(section_data, list):
        entries = []
        for index, value in enumerate(section_data, start=1):
            if isinstance(value, dict):
                name = text_from_value(
                    value.get("name")) or text_from_value(value.get("id"))
                entries.append((name or f"Entry {index}", dict(value)))
            else:
                entries.append((str(value), {"value": value}))
        return entries

    return [("Settings", {"value": section_data})]


def text_from_value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, dict):
        for key in ("name", "title", "id"):
            if key in value:
                return text_from_value(value[key])
        return ""
    if isinstance(value, str):
        text = value.strip()
        match = WIKILINK_RE.match(text)
        if match:
            return match.group(1).strip()
        return text
    return str(value).strip()


def wikilink(name: str) -> str:
    text = text_from_value(name)
    return f"[[{text}]]" if text else ""


def _object_note(
    vault_root: Path,
    object_type: str,
    key: str,
    raw: dict[str, Any],
    resolver: NameResolver,
    used_ids: set[str],
    report: ImportReport,
) -> ImportNote:
    name = _object_name(object_type, key, raw)
    existing_match = resolver.resolve((object_type,), name)
    existing_id = existing_match[0] if existing_match else None
    explicit_id = text_from_value(raw.get("id"))
    if existing_id:
        object_id = existing_id
        existing_path = resolver.existing_path(object_id)
        if existing_path is not None and existing_path.exists():
            existing_metadata, _existing_content = load_markdown(existing_path)
            name = text_from_value(
                existing_metadata.get("name")) or existing_match[1]
        else:
            name = existing_match[1]
    else:
        object_id = stable_id(object_type, name, used_ids,
                              explicit_id=explicit_id)
    resolver.add(object_type, name, object_id)

    metadata = _base_metadata(object_id, object_type, name, raw)
    if object_type in {"resource", "skill"} and slugify(key) != slugify(name):
        metadata["sourceKey"] = key
        report.record_schema_variant(f"{object_type} key/name mismatch")

    for field_name, value in raw.items():
        if field_name in BASE_NOTE_KEYS or field_name == "value":
            continue
        metadata[field_name] = value

    _apply_type_defaults(object_type, metadata, raw)
    _apply_relationships(metadata, raw, resolver, report, object_type, name)

    folder = TYPE_TO_FOLDER[object_type]
    path = resolver.existing_path(
        object_id) or vault_root / folder / f"{safe_filename(name)}.md"
    _mark_needs_review_if_uncertain(object_type, metadata, raw, path, report)
    return ImportNote(path=path, metadata=metadata, content=_body_for(object_type, metadata))


def _settings_note(vault_root: Path, section: str, raw: Any) -> ImportNote:
    path_text, object_id, name = SETTINGS_SECTIONS[section]
    settings = _normalize_settings(section, raw)
    metadata = {
        "id": object_id,
        "type": "config",
        "name": name,
        "status": "ready",
        "known": True,
        "settingsSection": section,
        "settings": settings,
        "export": {"voyage": False, "bespoke": True},
        "tags": ["vantarum/config", "vantarum/import"],
    }
    keys = sorted(settings) if isinstance(settings, dict) else []
    body = [
        f"# {name}",
        "",
        f"Imported `{section}` settings from Voyage JSON.",
        "",
        "## Imported Keys",
        "",
    ]
    if keys:
        body.extend(f"- `{key}`" for key in keys)
    else:
        body.append(
            "- Non-object settings payload; review frontmatter `settings`.")
    body.extend(
        [
            "",
            "## Design Notes",
            "",
            "This config note lets the compiler reconstruct the original settings section while the vault remains canonical.",
            "",
            GENERATED_MARKER,
        ]
    )
    return ImportNote(path=vault_root / path_text, metadata=metadata, content="\n".join(body) + "\n")


def _attribute_notes_from_settings(
    vault_root: Path,
    settings: Any,
    resolver: NameResolver,
    used_ids: set[str],
    report: ImportReport,
) -> list[ImportNote]:
    if not isinstance(settings, dict):
        return []
    attribute_names = settings.get("attributeNames")
    if not isinstance(attribute_names, list):
        return []

    stat_modifiers = settings.get("attributeStatModifiers")
    low_traits = settings.get("lowAttributeTraits")
    notes: list[ImportNote] = []
    for value in attribute_names:
        name = text_from_value(value)
        if not name:
            continue
        existing_id = resolver.existing_id("attribute", name)
        object_id = existing_id or stable_id("attribute", name, used_ids)
        resolver.add("attribute", name, object_id)

        raw: dict[str, Any] = {
            "name": name,
            "defaultValue": _number(settings, "startingAttributeValue", 3),
            "maxStartingValue": _number(settings, "maxStartingAttribute", 5),
            "lowThreshold": _number(settings, "lowAttributeThreshold", 2),
            "modifierAmount": 1,
        }
        metadata = _base_metadata(object_id, "attribute", name, raw)
        if isinstance(low_traits, dict) and name in low_traits:
            metadata["lowTrait"] = low_traits[name]
        if isinstance(stat_modifiers, dict) and isinstance(stat_modifiers.get(name), dict):
            modifier = stat_modifiers[name]
            variable = text_from_value(modifier.get("variable"))
            if variable:
                resolved = resolver.resolve(("resource",), variable)
                metadata["modifiesResource"] = wikilink(
                    resolved[1] if resolved else variable)
                if resolved:
                    metadata["modifiesResourceId"] = resolved[0]
                else:
                    report.record_unresolved_relationship(
                        f"attribute {name!r}: could not resolve resource modifier {variable!r}"
                    )
            metadata["modifierAmount"] = _number(
                modifier, "amount", raw["modifierAmount"])
        _apply_type_defaults("attribute", metadata, raw)
        path = resolver.existing_path(
            object_id) or vault_root / TYPE_TO_FOLDER["attribute"] / f"{safe_filename(name)}.md"
        notes.append(ImportNote(path=path, metadata=metadata,
                     content=_body_for("attribute", metadata)))
    return notes


def _base_metadata(object_id: str, object_type: str, name: str, raw: dict[str, Any]) -> dict[str, Any]:
    export = raw.get("export") if isinstance(raw.get("export"), dict) else None
    return {
        "id": object_id,
        "type": object_type,
        "name": name,
        "status": raw.get("status") if raw.get("status") in {"draft", "ready", "deprecated"} else "ready",
        "known": raw.get("known") if isinstance(raw.get("known"), bool) else True,
        "export": export or {"voyage": True, "bespoke": True},
        "tags": _tags_for(object_type, raw),
    }


def _apply_type_defaults(object_type: str, metadata: dict[str, Any], raw: dict[str, Any]) -> None:
    if object_type == "resource":
        metadata.setdefault("initialValue", _number(raw, "initialValue", 0))
        metadata.setdefault("maxValue", _number(raw, "maxValue", 0))
        metadata.setdefault("rechargeRate", _number(raw, "rechargeRate", 0))
        metadata.setdefault("restRechargeMultiplier", _number(
            raw, "restRechargeMultiplier", 0))
        metadata.setdefault("color", raw.get("color", "#ffffff"))
        metadata.setdefault("gainPerLevel", _number(raw, "gainPerLevel", 0))
        metadata.setdefault("isHealth", bool(raw.get("isHealth", False)))
        metadata.setdefault("resourceClass", raw.get(
            "resourceClass", "character_resource"))

    if object_type == "attribute":
        metadata.setdefault("displayName", raw.get(
            "displayName") or _title(metadata["name"]))
        metadata.setdefault("shortName", raw.get(
            "shortName") or _title(metadata["name"])[:3])
        metadata.setdefault("defaultValue", _number(raw, "defaultValue", 3))
        metadata.setdefault("maxStartingValue", _number(
            raw, "maxStartingValue", 5))
        metadata.setdefault("lowThreshold", _number(raw, "lowThreshold", 2))
        metadata.setdefault(
            "modifierAmount", _number(raw, "modifierAmount", 1))

    if object_type == "skill":
        metadata.setdefault("skillType", raw.get(
            "skillType") or raw.get("type") or "utility")
        if metadata["skillType"] not in {"combat", "utility"}:
            metadata["skillType"] = "utility"
        metadata.setdefault("attribute", text_from_value(raw.get("attribute")))
        if not isinstance(metadata.get("startingItems"), list):
            metadata["startingItems"] = _as_list(raw.get("startingItems"))
        else:
            metadata.setdefault("startingItems", [])

    if object_type == "ability":
        source_skill = metadata.pop("skill", raw.get("skill"))
        if source_skill is not None:
            metadata["sourceSkill"] = source_skill
        metadata.setdefault("description", raw.get("description", ""))
        if not isinstance(metadata.get("requirements"), list):
            metadata["requirements"] = _as_list(raw.get("requirements"))
        if not isinstance(metadata.get("bonus"), int | float):
            metadata["bonus"] = _number(raw, "bonus", 0)
        if not isinstance(metadata.get("cooldown"), int | float):
            metadata["cooldown"] = _number(raw, "cooldown", 0)

    if object_type == "trigger":
        if not isinstance(metadata.get("conditions"), list):
            metadata["conditions"] = _as_list(raw.get("conditions"))
        if not isinstance(metadata.get("effects"), list):
            metadata["effects"] = _as_list(raw.get("effects"))
        if not isinstance(metadata.get("script"), str):
            metadata["script"] = str(raw.get("script", ""))
        if not isinstance(metadata.get("recurring"), bool):
            metadata["recurring"] = bool(raw.get("recurring", False))

    if object_type == "faction":
        metadata.setdefault("factionType", raw.get("factionType") or "minor")
        metadata.setdefault("values", _as_list(raw.get("values")))
        metadata.setdefault("conflicts", _as_list(raw.get("conflicts")))
        metadata.setdefault("conflictIds", _as_list(raw.get("conflictIds")))
        metadata.setdefault("signature", raw.get("signature", ""))
        metadata.setdefault("hiddenInfo", raw.get("hiddenInfo", ""))

    if object_type == "region":
        metadata.setdefault("basicInfo", raw.get(
            "basicInfo") or raw.get("description", ""))
        metadata.setdefault("x", _number(raw, "x", 0))
        metadata.setdefault("y", _number(raw, "y", 0))
        metadata.setdefault("factions", _as_list(raw.get("factions")))
        metadata.setdefault("factionIds", _as_list(raw.get("factionIds")))
        metadata.setdefault("hiddenInfo", raw.get("hiddenInfo", ""))
        metadata.setdefault("imageUrl", raw.get("imageUrl", ""))

    if object_type == "location":
        metadata.setdefault("basicInfo", raw.get(
            "basicInfo") or raw.get("description", ""))
        metadata.setdefault("x", _number(raw, "x", 0))
        metadata.setdefault("y", _number(raw, "y", 0))
        metadata.setdefault("radius", _number(raw, "radius", 10))
        metadata.setdefault("complexityType", raw.get(
            "complexityType", "complex"))
        metadata.setdefault("detailType", raw.get("detailType", "detailed"))
        metadata.setdefault("areas", raw.get("areas")
                            if isinstance(raw.get("areas"), dict) else {})
        metadata.setdefault("factions", _as_list(raw.get("factions")))
        metadata.setdefault("factionIds", _as_list(raw.get("factionIds")))
        metadata.setdefault("visualTags", _as_list(raw.get("visualTags")))
        metadata.setdefault("hiddenInfo", raw.get("hiddenInfo", ""))

    if object_type == "trait":
        metadata.setdefault("category", raw.get("category", "background"))
        metadata.setdefault("requirements", _as_list(raw.get("requirements")))
        metadata.setdefault("effects", _as_list(raw.get("effects")))

    if object_type == "item":
        metadata.setdefault("itemType", raw.get("itemType")
                            or raw.get("category") or "gear")
        metadata.setdefault("cost", _number(raw, "cost", 0))
        metadata.setdefault("rarity", raw.get("rarity", "common"))
        metadata.setdefault("effects", _as_list(raw.get("effects")))

    if object_type == "npc":
        metadata.setdefault("role", raw.get("role", ""))
        metadata.setdefault("hiddenInfo", raw.get("hiddenInfo", ""))


def _normalize_settings(section: str, raw: Any) -> Any:
    if not isinstance(raw, dict):
        return raw
    settings = dict(raw)
    if section == "itemSettings":
        settings["startingItems"] = _normalize_starting_items(
            settings.get("startingItems"))
    return settings


def _normalize_starting_items(value: Any) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    for item in _as_list(value):
        if isinstance(item, dict):
            item_name = text_from_value(
                item.get("item") or item.get("name") or item.get("id"))
            quantity = item.get("quantity", 1)
        else:
            item_name = text_from_value(item)
            quantity = 1
        if not item_name:
            continue
        if not isinstance(quantity, int | float):
            quantity = 1
        normalized.append({"item": slugify(item_name), "quantity": quantity})
    return normalized


def _apply_relationships(
    metadata: dict[str, Any],
    raw: dict[str, Any],
    resolver: NameResolver,
    report: ImportReport,
    object_type: str,
    name: str,
) -> None:
    for source_field, (link_field, id_field, target_types) in RELATIONSHIP_FIELDS.items():
        candidates = [raw.get(source_field), raw.get(
            link_field), raw.get(id_field)]
        raw_value = next(
            (candidate for candidate in candidates if candidate), None)
        if not raw_value:
            continue
        resolved = next(
            (match for candidate in candidates if candidate for match in [
             resolver.resolve(target_types, candidate)] if match),
            None,
        )
        link_name = resolved[1] if resolved else text_from_value(raw_value)
        metadata[link_field] = wikilink(link_name)
        if resolved:
            metadata[id_field] = resolved[0]
        else:
            metadata.pop(id_field, None)
            report.record_unresolved_relationship(
                f"{object_type} {name!r}: could not resolve {source_field} {raw_value!r}"
            )

    for source_field, (link_field, id_field, target_types) in LIST_RELATIONSHIP_FIELDS.items():
        values = raw.get(source_field) or raw.get(link_field) or []
        ids = raw.get(id_field) or []
        if not values and not ids:
            continue
        resolved_links: list[str] = []
        resolved_ids: list[str] = []
        values_list = _as_list(values)
        ids_list = _as_list(ids)
        paired_count = max(len(values_list), len(ids_list))
        for index in range(paired_count):
            value = values_list[index] if index < len(values_list) else None
            stable_id_value = ids_list[index] if index < len(
                ids_list) else None
            candidates = [value, stable_id_value]
            raw_value = next(
                (candidate for candidate in candidates if candidate), None)
            resolved = next(
                (
                    match
                    for candidate in candidates
                    if candidate
                    for match in [resolver.resolve(target_types, candidate)]
                    if match
                ),
                None,
            )
            link_name = resolved[1] if resolved else text_from_value(raw_value)
            if link_name:
                resolved_links.append(wikilink(link_name))
            if resolved:
                resolved_ids.append(resolved[0])
            else:
                report.record_unresolved_relationship(
                    f"{object_type} {name!r}: could not resolve {source_field} entry {raw_value!r}"
                )
        metadata[link_field] = resolved_links
        if resolved_ids:
            metadata[id_field] = resolved_ids
        else:
            metadata.pop(id_field, None)

    if object_type == "skill":
        raw_attribute = raw.get("attributeId") or raw.get(
            "attribute") or metadata.get("attribute")
        resolved = resolver.resolve(("attribute",), raw_attribute)
        if resolved:
            metadata["attributeId"] = resolved[0]
            metadata["attribute"] = resolved[1]
        elif raw_attribute:
            metadata["attribute"] = text_from_value(raw_attribute)
            report.record_unresolved_relationship(
                f"skill {name!r}: could not resolve attribute {raw_attribute!r}")

    if object_type == "region" and not metadata.get("realmId"):
        default_realm = resolver.resolve(("realm",), raw.get("realm")) or resolver.resolve(
            ("realm",), "Vantarum Hive"
        )
        if default_realm:
            metadata["realm"] = wikilink(default_realm[1])
            metadata["realmId"] = default_realm[0]
            if not text_from_value(raw.get("realm") or raw.get("realmId")):
                report.record_schema_variant("region missing realm defaulted")
        else:
            report.record_unresolved_relationship(
                f"region {name!r}: could not resolve realm {raw.get('realm')!r}"
            )


def _body_for(object_type: str, metadata: dict[str, Any]) -> str:
    name = metadata.get("name", "Imported Object")
    basic_info = metadata.get("basicInfo") or metadata.get("description") or ""
    lines = [f"# {name}", ""]

    if object_type == "resource":
        usage = metadata.get(
            "usageInstructions") or basic_info or "Imported resource setting."
        lines.extend([str(usage), "", "## Design Notes",
                     "", "Imported from Voyage JSON."])
    elif object_type == "faction":
        lines.extend(
            [str(basic_info or f"{name} is an imported faction."), ""])
        _extend_list_section(lines, "Values", metadata.get("values"))
        _extend_list_section(lines, "Conflicts", metadata.get("conflicts"))
        _extend_secret(lines, metadata.get("hiddenInfo"))
    elif object_type == "location":
        lines.extend(
            [str(basic_info or f"{name} is an imported location."), ""])
        lines.extend(["## Scene Pressures", "", "- Add pressures here.", ""])
        _extend_list_section(lines, "Factions Present",
                             metadata.get("factions"))
        _extend_secret(lines, metadata.get("hiddenInfo"))
    elif object_type == "skill":
        lines.extend([str(basic_info or metadata.get(
            "description") or "Imported skill."), ""])
        lines.extend(["## Use When", "", "-", "",
                     "## Failure Complications", "", "-"])
    elif object_type == "trigger":
        _extend_list_section(lines, "Conditions", metadata.get("conditions"))
        _extend_list_section(lines, "Effects", metadata.get("effects"))
    else:
        if basic_info:
            lines.extend([str(basic_info), ""])
        if metadata.get("hiddenInfo"):
            _extend_secret(lines, metadata.get("hiddenInfo"))
        lines.extend(["## Design Notes", "", "Imported from Voyage JSON."])

    if metadata.get("needs_review"):
        lines.extend(
            [
                "",
                "## Import Review",
                "",
                "This note contains legacy or unsupported source data and should be reviewed before promotion.",
            ]
        )

    lines.extend(["", GENERATED_MARKER])
    return "\n".join(lines).rstrip() + "\n"


def _write_note(note: ImportNote, mode: ImportMode, report: ImportReport) -> None:
    existed = note.path.exists()
    if note.path.exists() and mode == "create-only":
        report.skipped.append(note.path)
        return

    if note.path.exists() and mode == "merge":
        existing_metadata, existing_content = load_markdown(note.path)
        merged_metadata = dict(existing_metadata)
        merged_metadata.update(note.metadata)
        content = note.content if GENERATED_MARKER in existing_content else existing_content
        save_markdown(note.path, merged_metadata, content)
        report.updated.append(note.path)
        return

    save_markdown(note.path, note.metadata, note.content)
    if existed:
        report.updated.append(note.path)
    else:
        report.created.append(note.path)


def _build_resolver(index: VaultIndex, data: dict[str, Any]) -> NameResolver:
    resolver = NameResolver()
    used: set[str] = set(index.by_id)

    for obj in index.objects:
        object_type = obj.type
        name = obj.name
        object_id = obj.id
        if object_type and name and object_id:
            resolver.add(object_type, name, object_id, obj.path)

    for section, object_type in SECTION_TO_TYPE.items():
        if section not in data:
            continue
        if section == "attributeSettings" and _looks_like_settings_only(data[section]):
            continue
        for key, raw in iter_entries(data[section]):
            name = _object_name(object_type, key, raw)
            explicit = text_from_value(raw.get("id"))
            object_id = resolver.existing_id(object_type, name) or stable_id(
                object_type, name, used, explicit_id=explicit
            )
            resolver.add(object_type, name, object_id)
    return resolver


def _object_name(object_type: str, key: str, raw: dict[str, Any]) -> str:
    if object_type == "attribute":
        return text_from_value(raw.get("name")) or slugify(key)
    return text_from_value(raw.get("name")) or _title(key)


def _tags_for(object_type: str, raw: dict[str, Any]) -> list[str]:
    tags = raw.get("tags") if isinstance(raw.get("tags"), list) else []
    base = f"vantarum/{object_type}"
    result = [base]
    result.extend(str(tag) for tag in tags if str(tag) != base)
    return result


def _extend_list_section(lines: list[str], heading: str, values: Any) -> None:
    items = _as_list(values)
    if not items:
        return
    lines.extend([f"## {heading}", ""])
    lines.extend(f"- {item}" for item in items)
    lines.append("")


def _extend_secret(lines: list[str], hidden_info: Any) -> None:
    text = text_from_value(hidden_info)
    if not text:
        return
    lines.extend(["## Hidden Info", "", "> [!secret]", f"> {text}", ""])


def _mark_needs_review_if_uncertain(
    object_type: str,
    metadata: dict[str, Any],
    raw: dict[str, Any],
    path: Path,
    report: ImportReport,
) -> None:
    known_fields = REVIEW_KNOWN_FIELDS_BY_TYPE.get(object_type)
    if known_fields is None:
        return

    common_fields = BASE_NOTE_KEYS | {"value", "sourceKey"}
    legacy_data = {
        key: value
        for key, value in raw.items()
        if key not in common_fields and key not in known_fields
    }
    uncertain_reasons: list[str] = []

    if "value" in raw:
        uncertain_reasons.append("primitive or wrapped legacy value")
    if legacy_data:
        uncertain_reasons.append(
            "unsupported fields: " + ", ".join(sorted(legacy_data)))

    if object_type == "ability" and "requirements" in raw and not isinstance(raw["requirements"], list):
        uncertain_reasons.append("requirements was not an array")
    if object_type == "trigger":
        for field_name in ("conditions", "effects"):
            if field_name in raw and not isinstance(raw[field_name], list):
                uncertain_reasons.append(f"{field_name} was not an array")
        if "recurring" in raw and not isinstance(raw["recurring"], bool):
            uncertain_reasons.append("recurring was not a boolean")

    if not uncertain_reasons:
        return

    metadata["needs_review"] = True
    metadata["reviewReasons"] = uncertain_reasons
    export = metadata.get("export") if isinstance(
        metadata.get("export"), dict) else {}
    metadata["export"] = {"voyage": False,
                          "bespoke": bool(export.get("bespoke", True))}
    if legacy_data:
        metadata["legacyData"] = legacy_data
    if raw.get("status") not in {"ready", "deprecated"}:
        metadata["status"] = "draft"
    report.record_needs_review(path)
    report.record_schema_variant(f"legacy {object_type} shape")


def _path_text(path: Path | None, vault_root: Path | None = None) -> str:
    if path is None:
        return ""
    if vault_root is not None:
        try:
            return str(path.relative_to(vault_root))
        except ValueError:
            pass
    return str(path)


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    if isinstance(value, tuple | set):
        return list(value)
    return [value]


def _number(raw: dict[str, Any], key: str, default: int | float) -> int | float:
    value = raw.get(key, default)
    return value if isinstance(value, int | float) else default


def _title(value: Any) -> str:
    text = text_from_value(value)
    if not text:
        return "Imported Object"
    if "_" in text:
        return text.replace("_", " ").title()
    if text.islower():
        return text.title()
    return text


def _name_key(value: str) -> str:
    return text_from_value(value).strip().casefold()


def _looks_like_settings_only(section_data: Any) -> bool:
    if not isinstance(section_data, dict) or not section_data:
        return False
    objectish = {"name", "id", "type",
                 "initialValue", "defaultValue", "maxValue"}
    return not any(isinstance(value, dict) and objectish.intersection(value) for value in section_data.values())


def safe_filename(value: Any) -> str:
    text = text_from_value(value) or "Imported Object"
    text = re.sub(r'[<>:"/\\|?*]+', "-", text).strip().strip(".")
    return text or "Imported Object"
