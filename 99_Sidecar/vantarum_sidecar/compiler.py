from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .vault_index import VaultIndex


WIKILINK_RE = re.compile(r"^\[\[([^\]|]+)(?:\|[^\]]+)?\]\]$")

OBSIDIAN_ONLY_KEYS = {
    "aliases",
    "cssclasses",
    "export",
    "id",
    "legacyData",
    "needs_review",
    "status",
    "reviewReasons",
    "sourceKey",
    "sourceSkill",
    "tags",
    "type",
}

STABLE_ID_KEYS = {
    "attributeId",
    "baseLocationId",
    "campaignId",
    "conflictIds",
    "currentRegionId",
    "factionId",
    "factionIds",
    "leaderId",
    "locationId",
    "modifiesResourceId",
    "realmId",
    "regionId",
}

SECTION_BY_TYPE = {
    "resource": "resourceSettings",
    "attribute": "attributeSettings",
    "skill": "skills",
    "ability": "abilities",
    "trigger": "triggers",
    "faction": "factions",
    "realm": "realms",
    "region": "regions",
    "location": "locations",
    "trait": "traits",
    "item": "items",
    "npc": "npcs",
}

CONFIG_SETTINGS_SECTIONS = (
    "attributeSettings",
    "combatSettings",
    "itemSettings",
    "skillSettings",
    "locationSettings",
    "resourceSettings",
    "storySettings",
    "storyStarts",
    "otherSettings",
    "tipSettings",
    "nameFilterSettings",
    "death",
)


def strip_wikilink(value: str) -> str:
    match = WIKILINK_RE.match(value.strip())
    if match:
        return match.group(1)
    return value


def normalize_links(value: Any) -> Any:
    if isinstance(value, str):
        return strip_wikilink(value)
    if isinstance(value, list):
        return [normalize_links(item) for item in value]
    if isinstance(value, dict):
        return {key: normalize_links(item) for key, item in value.items()}
    return value


def clean_for_export(metadata: dict[str, Any]) -> dict[str, Any]:
    cleaned = {
        key: value
        for key, value in metadata.items()
        if key not in OBSIDIAN_ONLY_KEYS and key not in STABLE_ID_KEYS
    }
    return normalize_links(cleaned)


def wants_export(metadata: dict[str, Any], target: str) -> bool:
    export_flags = metadata.get("export", {})
    if not isinstance(export_flags, dict):
        return True
    return export_flags.get(target) is not False


def compile_runtime_bundle(index: VaultIndex) -> dict[str, Any]:
    from .validator import validate_vault

    validation_report = validate_vault(index)
    bundle: dict[str, Any] = {
        "schemaVersion": 1,
        "objects": {},
        "byType": {},
        "byName": {},
        "links": {"outboundByObject": {}, "unresolved": []},
        "validation": {
            "ok": validation_report.ok,
            "errors": validation_report.errors,
            "warnings": validation_report.warnings,
        },
    }

    for obj in index.objects:
        metadata = obj.metadata
        object_id = metadata.get("id")
        object_type = metadata.get("type")

        if not isinstance(object_id, str) or not isinstance(object_type, str):
            continue
        if not wants_export(metadata, "bespoke"):
            continue

        bundle["objects"][object_id] = {
            "id": object_id,
            "type": object_type,
            "metadata": metadata,
            "content": obj.content,
            "path": str(obj.path.relative_to(index.root)),
            "outboundLinks": obj.outbound_links,
            "export": metadata.get("export", {}),
            "relationships": normalized_relationships(metadata),
        }
        bundle["byType"].setdefault(object_type, []).append(object_id)
        object_name = metadata.get("name")
        if isinstance(object_name, str):
            bundle["byName"].setdefault(object_name, []).append(object_id)
        bundle["links"]["outboundByObject"][object_id] = obj.outbound_links

    for object_ids in bundle["byType"].values():
        object_ids.sort()
    for object_ids in bundle["byName"].values():
        object_ids.sort()
    bundle["links"]["unresolved"] = find_unresolved_links(index)

    return bundle


def normalized_relationships(metadata: dict[str, Any]) -> dict[str, Any]:
    relationships: dict[str, Any] = {}
    for key in sorted(STABLE_ID_KEYS):
        value = metadata.get(key)
        if value in (None, "", []):
            continue
        relationships[key] = value
    return relationships


def compile_voyage_export(index: VaultIndex) -> dict[str, Any]:
    output: dict[str, Any] = {section: {}
                              for section in SECTION_BY_TYPE.values()}
    for section in CONFIG_SETTINGS_SECTIONS:
        output.setdefault(section, {})

    for object_type, section in SECTION_BY_TYPE.items():
        for obj in index.by_type.get(object_type, []):
            metadata = obj.metadata

            if not wants_export(metadata, "voyage"):
                continue

            name = metadata.get("name")
            if not isinstance(name, str):
                continue

            output[section][name] = clean_for_export(metadata)

    for obj in index.by_type.get("config", []):
        metadata = obj.metadata
        settings_section = metadata.get("settingsSection")
        settings = metadata.get("settings")
        if isinstance(settings_section, str) and settings_section in CONFIG_SETTINGS_SECTIONS:
            section_output = output.setdefault(settings_section, {})
            if isinstance(settings, dict):
                for key, value in normalize_links(settings).items():
                    section_output.setdefault(key, value)

    return output


def collect_export_diagnostics(index: VaultIndex) -> dict[str, Any]:
    skipped: list[dict[str, str]] = []
    for obj in index.objects:
        metadata = obj.metadata
        object_id = metadata.get("id")
        object_type = metadata.get("type")
        if not isinstance(object_id, str) or not isinstance(object_type, str):
            continue
        export_flags = metadata.get("export", {})
        if isinstance(export_flags, dict) and not any(export_flags.get(flag, True) for flag in ("voyage", "bespoke")):
            skipped.append({"id": object_id, "type": object_type,
                           "reason": "all export flags false"})
        elif isinstance(export_flags, dict) and export_flags.get("voyage") is False:
            skipped.append({"id": object_id, "type": object_type,
                           "reason": "voyage export false"})

    return {
        "countsByType": {object_type: len(objects) for object_type, objects in sorted(index.by_type.items())},
        "skipped": skipped,
        "unresolvedLinks": find_unresolved_links(index),
    }


def find_unresolved_links(index: VaultIndex) -> list[dict[str, str]]:
    unresolved: list[dict[str, str]] = []
    known_names = set(index.by_name)
    for obj in index.objects:
        for link in obj.outbound_links:
            if link not in known_names:
                unresolved.append(
                    {
                        "path": str(obj.path.relative_to(index.root)),
                        "link": link,
                    }
                )
    return unresolved


def write_export_report(
    path: Path,
    index: VaultIndex,
    *,
    generated_paths: list[Path] | None = None,
    warnings: list[str] | None = None,
) -> None:
    diagnostics = collect_export_diagnostics(index)
    generated_paths = generated_paths or []
    warnings = warnings or []

    lines = ["# Vantarum Export Report", ""]
    lines.extend(["## Object Counts", ""])
    for object_type, count in diagnostics["countsByType"].items():
        lines.append(f"- {object_type}: {count}")

    lines.extend(["", "## Generated Files", ""])
    if generated_paths:
        lines.extend(
            f"- `{generated_path}`" for generated_path in generated_paths)
    else:
        lines.append("- None recorded")

    lines.extend(["", "## Skipped Objects", ""])
    if diagnostics["skipped"]:
        for skipped in diagnostics["skipped"]:
            lines.append(
                f"- `{skipped['id']}` ({skipped['type']}): {skipped['reason']}")
    else:
        lines.append("- None")

    lines.extend(["", "## Unresolved Links", ""])
    if diagnostics["unresolvedLinks"]:
        for item in diagnostics["unresolvedLinks"]:
            lines.append(f"- `{item['path']}` -> `[[{item['link']}]]`")
    else:
        lines.append("- None")

    lines.extend(["", "## Warnings", ""])
    if warnings:
        lines.extend(f"- {warning}" for warning in warnings)
    else:
        lines.append("- None")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(
        data, indent=2, ensure_ascii=False), encoding="utf-8")
