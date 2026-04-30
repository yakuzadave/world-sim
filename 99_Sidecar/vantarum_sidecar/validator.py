from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from .models import MODEL_BY_TYPE
from .vault_index import VaultIndex


STABLE_ID_RE = re.compile(r"^[a-z][a-z0-9_]*\.[a-z0-9_]+(?:\.[a-z0-9_]+)*$")
WIKILINK_RE = re.compile(r"^\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]$")
DUPLICATE_DISPLAY_NAME_WARNING_RE = re.compile(
    r"^Duplicate display name (?P<name>.+?) appears across types: (?P<types>.+)$"
)
VALIDATION_SETTINGS_IDS = (
    "system.validation_settings", "config.validation_settings")

CANONICAL_ATTRIBUTES = {
    "movement",
    "weapon_skill",
    "ballistic_skill",
    "strength",
    "toughness",
    "wounds",
    "initiative",
    "attacks",
    "leadership",
    "cool",
    "willpower",
    "intellect",
}

SCALAR_REFERENCE_FIELDS: dict[str, tuple[str, ...]] = {
    "attributeId": "attribute",
    "baseLocationId": ("location", "region"),
    "campaignId": "campaign",
    "currentRegionId": "region",
    "factionId": "faction",
    "leaderId": "npc",
    "locationId": "location",
    "modifiesResourceId": "resource",
    "realmId": "realm",
    "regionId": "region",
}

SCALAR_REFERENCE_FIELDS = {
    key: value if isinstance(value, tuple) else (value,)
    for key, value in SCALAR_REFERENCE_FIELDS.items()
}

LIST_REFERENCE_FIELDS: dict[str, tuple[str, ...]] = {
    "activeFactionIds": "faction",
    "conflictIds": "faction",
    "factionIds": "faction",
}

LIST_REFERENCE_FIELDS = {
    key: value if isinstance(value, tuple) else (value,)
    for key, value in LIST_REFERENCE_FIELDS.items()
}

LINK_ID_PAIRS = {
    "attribute": ("attribute", "attributeId", ("attribute",)),
    "baseLocation": ("baseLocation", "baseLocationId", ("location", "region")),
    "campaign": ("campaign", "campaignId", ("campaign",)),
    "currentRegion": ("currentRegion", "currentRegionId", ("region",)),
    "faction": ("faction", "factionId", ("faction",)),
    "leader": ("leader", "leaderId", ("npc",)),
    "location": ("location", "locationId", ("location",)),
    "modifiesResource": ("modifiesResource", "modifiesResourceId", ("resource",)),
    "realm": ("realm", "realmId", ("realm",)),
    "region": ("region", "regionId", ("region",)),
}

LIST_LINK_ID_PAIRS = {
    "conflicts": ("conflicts", "conflictIds", ("faction",)),
    "factions": ("factions", "factionIds", ("faction",)),
}


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def validate_vault(
    index: VaultIndex,
    *,
    strict: bool = False,
    warnings_as_errors: bool = False,
    extension_mode: bool = False,
) -> ValidationReport:
    report = ValidationReport()

    for object_id, first_path, second_path in index.duplicate_ids:
        report.errors.append(
            f"Duplicate id {object_id!r}: {first_path} and {second_path}")

    for object_type, name, first_path, second_path in index.duplicate_type_names:
        report.errors.append(
            f"Duplicate ({object_type}, name={name!r}): {first_path} and {second_path}"
        )

    for warning in index.warnings:
        if not _is_allowed_duplicate_display_name_warning(index, warning):
            report.warnings.append(warning)

    for obj in index.objects:
        metadata = obj.metadata
        object_id = metadata.get("id")
        object_type = metadata.get("type")

        _validate_required_base_fields(metadata, obj.path, report)

        if not isinstance(object_id, str) or not STABLE_ID_RE.match(object_id):
            report.errors.append(
                f"{obj.path}: missing or invalid stable id {object_id!r}")

        if not isinstance(object_type, str):
            report.errors.append(f"{obj.path}: missing string type")
            continue

        model = MODEL_BY_TYPE.get(object_type)
        if model is None:
            report.errors.append(
                f"{obj.path}: unsupported note type {object_type!r}")
            continue

        try:
            model.model_validate(metadata)
        except ValidationError as exc:
            report.errors.append(f"{obj.path}: {exc}")

        _validate_tag(metadata, obj.path, report)
        _validate_object_rules(metadata, obj.path, index,
                               report, strict, extension_mode)

    _validate_references(index, report)
    _validate_link_id_pairs(index, report)

    if warnings_as_errors and report.warnings:
        report.errors.extend(
            f"warning treated as error: {warning}" for warning in report.warnings)

    return report


def _validate_required_base_fields(
    metadata: dict[str, object], path: Path, report: ValidationReport
) -> None:
    for field_name in ("id", "type", "name", "status", "known", "export"):
        if field_name not in metadata:
            report.errors.append(
                f"{path}: missing required field {field_name!r}")

    if "known" in metadata and not isinstance(metadata.get("known"), bool):
        report.errors.append(f"{path}: known must be a boolean")

    export = metadata.get("export")
    if not isinstance(export, dict):
        report.errors.append(f"{path}: export must be an object")
    elif not all(isinstance(export.get(flag), bool) for flag in ("voyage", "bespoke")):
        report.errors.append(
            f"{path}: export.voyage and export.bespoke must be booleans")


def _is_allowed_duplicate_display_name_warning(index: VaultIndex, warning: str) -> bool:
    match = DUPLICATE_DISPLAY_NAME_WARNING_RE.match(warning)
    if match is None:
        return False

    raw_name = match.group("name").strip()
    if len(raw_name) >= 2 and raw_name[0] == raw_name[-1] == "'":
        name = raw_name[1:-1]
    else:
        name = raw_name

    settings = _validation_settings(index)
    duplicate_settings = settings.get("duplicateDisplayNames", {})
    if not isinstance(duplicate_settings, dict):
        return False

    allowed = duplicate_settings.get("allowed", [])
    if not isinstance(allowed, list):
        return False

    objects = index.by_name.get(name, [])
    actual_types = {obj.type for obj in objects if isinstance(obj.type, str)}
    actual_ids = {obj.id for obj in objects if isinstance(obj.id, str)}

    if _is_allowed_by_flat_duplicate_name_settings(settings, name, actual_ids):
        return True

    for entry in allowed:
        if isinstance(entry, str):
            if entry == name:
                return True
            continue
        if not isinstance(entry, dict) or entry.get("name") != name:
            continue

        configured_types = entry.get("types")
        if isinstance(configured_types, list):
            expected_types = {
                item for item in configured_types if isinstance(item, str)}
            if expected_types and expected_types != actual_types:
                continue

        configured_ids = entry.get("ids")
        if isinstance(configured_ids, list):
            expected_ids = {
                item for item in configured_ids if isinstance(item, str)}
            if expected_ids and expected_ids != actual_ids:
                continue

        return True

    return False


def _is_allowed_by_flat_duplicate_name_settings(
    settings: dict[str, Any], name: str, actual_ids: set[str]
) -> bool:
    allowed = settings.get("allowedDuplicateNames")
    if not isinstance(allowed, list):
        return False

    allowed_strings = {entry for entry in allowed if isinstance(entry, str)}
    if name in allowed_strings:
        return True

    stable_id_entries = {entry for entry in allowed_strings if "." in entry}
    return bool(actual_ids) and actual_ids.issubset(stable_id_entries)


def _validation_settings(index: VaultIndex) -> dict[str, Any]:
    obj = next((index.by_id.get(object_id)
               for object_id in VALIDATION_SETTINGS_IDS if object_id in index.by_id), None)
    if obj is None:
        return {}
    settings = obj.metadata.get("settings")
    return settings if isinstance(settings, dict) else {}


def _validate_tag(metadata: dict[str, object], path: object, report: ValidationReport) -> None:
    object_type = metadata.get("type")
    tags = metadata.get("tags", [])
    expected = f"vantarum/{object_type}"

    if isinstance(object_type, str) and isinstance(tags, list) and expected not in tags:
        report.warnings.append(f"{path}: expected tag {expected!r}")


def _validate_object_rules(
    metadata: dict[str, object],
    path: object,
    index: VaultIndex,
    report: ValidationReport,
    strict: bool,
    extension_mode: bool,
) -> None:
    object_type = metadata.get("type")

    if object_type == "resource":
        for field_name in (
            "initialValue",
            "maxValue",
            "rechargeRate",
            "restRechargeMultiplier",
            "gainPerLevel",
        ):
            _require_number(metadata, field_name, path, report)
        if not isinstance(metadata.get("isHealth"), bool):
            report.errors.append(f"{path}: isHealth must be a boolean")
        _validate_resource_filename(metadata, path, report)

    if object_type == "attribute":
        name = metadata.get("name")
        if isinstance(name, str) and name not in CANONICAL_ATTRIBUTES and not extension_mode:
            message = f"{path}: attribute {name!r} is outside the canonical twelve"
            if strict:
                report.errors.append(message)
            else:
                report.warnings.append(message)

    if object_type == "skill":
        if not metadata.get("attribute"):
            report.errors.append(f"{path}: skill must declare attribute")
        if metadata.get("skillType") not in {"combat", "utility"}:
            report.errors.append(
                f"{path}: skillType must be 'combat' or 'utility'")
        _validate_skill_attribute_match(metadata, path, index, report)

    if object_type == "ability":
        _require_list(metadata, "requirements", path, report)
        _require_number(metadata, "bonus", path, report)
        _require_number(metadata, "cooldown", path, report)

    if object_type == "trigger":
        _require_list(metadata, "conditions", path, report)
        _require_list(metadata, "effects", path, report)
        if not isinstance(metadata.get("script"), str):
            report.errors.append(f"{path}: trigger script must be a string")
        if not isinstance(metadata.get("recurring"), bool):
            report.errors.append(
                f"{path}: trigger recurring must be a boolean")

    if object_type == "faction":
        if metadata.get("known") is True and not metadata.get("baseLocationId"):
            report.errors.append(
                f"{path}: known faction must declare baseLocationId")
        _require_list(metadata, "values", path, report)
        _require_list(metadata, "conflicts", path, report)
        if not metadata.get("signature"):
            report.errors.append(f"{path}: faction must declare signature")

    if object_type == "region":
        for field_name in ("x", "y"):
            _require_number(metadata, field_name, path, report)
        for field_name in ("realm", "realmId", "hiddenInfo", "imageUrl"):
            if field_name not in metadata:
                report.errors.append(f"{path}: region missing {field_name}")
        _require_list(metadata, "factions", path, report)
        _require_list(metadata, "factionIds", path, report)

    if object_type == "location":
        for field_name in ("x", "y", "radius"):
            _require_number(metadata, field_name, path, report)
        for field_name in (
            "region",
            "regionId",
            "complexityType",
            "detailType",
            "areas",
            "hiddenInfo",
        ):
            if field_name not in metadata:
                report.errors.append(f"{path}: location missing {field_name}")
        _require_list(metadata, "factions", path, report)
        _require_list(metadata, "factionIds", path, report)
        _require_list(metadata, "visualTags", path, report)
        if not isinstance(metadata.get("areas"), dict):
            report.errors.append(f"{path}: areas must be an object")

    if object_type == "trait":
        _validate_trait_requirements(metadata, path, index, report)

    if object_type == "item":
        _validate_item_settings(metadata, path, index, report)


def _validate_resource_filename(
    metadata: dict[str, object], path: object, report: ValidationReport
) -> None:
    name = metadata.get("name")
    if not isinstance(name, str) or not isinstance(path, Path):
        return
    filename_slug = path.stem.strip().lower().replace(" ", "_").replace("-", "_")
    name_slug = name.strip().lower().replace(" ", "_").replace("-", "_")
    if filename_slug != name_slug:
        report.warnings.append(
            f"{path}: resource name {name!r} differs from filename {path.stem!r}")


def _validate_skill_attribute_match(
    metadata: dict[str, object], path: object, index: VaultIndex, report: ValidationReport
) -> None:
    attribute_id = metadata.get("attributeId")
    attribute = metadata.get("attribute")
    if not isinstance(attribute_id, str) or not attribute_id:
        return
    target = index.by_id.get(attribute_id)
    if target is None:
        return
    target_name = target.metadata.get("name")
    if isinstance(attribute, str) and isinstance(target_name, str) and attribute != target_name:
        report.errors.append(
            f"{path}: attribute {attribute!r} does not match attributeId {attribute_id!r} "
            f"resolved name {target_name!r}"
        )


def _validate_trait_requirements(
    metadata: dict[str, object], path: object, index: VaultIndex, report: ValidationReport
) -> None:
    requirements = metadata.get("requirements", [])
    if not isinstance(requirements, list):
        report.errors.append(f"{path}: requirements must be a list")
        return

    allowed_types = {"skill", "attribute", "resource", "ability"}
    names_by_allowed_type = {
        str(obj.metadata.get("name"))
        for object_type in allowed_types
        for obj in index.by_type.get(object_type, [])
        if isinstance(obj.metadata.get("name"), str)
    }
    for requirement in requirements:
        if not isinstance(requirement, str):
            report.errors.append(
                f"{path}: requirement {requirement!r} must be a string")
            continue
        if STABLE_ID_RE.match(requirement):
            required_type = requirement.split(".", 1)[0]
            if required_type in allowed_types and requirement not in index.by_id:
                report.errors.append(
                    f"{path}: requirement references missing id {requirement!r}")
            continue
        if requirement and requirement not in names_by_allowed_type:
            report.warnings.append(
                f"{path}: requirement name {requirement!r} did not resolve")


def _validate_item_settings(
    metadata: dict[str, object], path: object, index: VaultIndex, report: ValidationReport
) -> None:
    item_settings = _settings(index, "system.item_settings")
    combat_settings = _settings(index, "system.combat_settings")
    category = metadata.get("category") or metadata.get("itemType")
    if item_settings and category:
        valid_categories = _setting_values(item_settings, "categories") or _setting_values(
            item_settings, "itemTypes"
        )
        if valid_categories and category not in valid_categories:
            report.warnings.append(
                f"{path}: item category {category!r} is not in item settings")
    damage_type = metadata.get("damageType")
    if combat_settings and damage_type:
        damage_types = _setting_values(combat_settings, "damageTypes")
        if damage_types and damage_type not in damage_types:
            report.warnings.append(
                f"{path}: damageType {damage_type!r} is not in combat settings")


def _require_list(
    metadata: dict[str, object], field_name: str, path: object, report: ValidationReport
) -> None:
    if not isinstance(metadata.get(field_name), list):
        report.errors.append(f"{path}: {field_name} must be a list")


def _require_number(
    metadata: dict[str, object], field_name: str, path: object, report: ValidationReport
) -> None:
    value = metadata.get(field_name)
    if not isinstance(value, int | float):
        report.errors.append(f"{path}: {field_name} must be a number")


def _validate_references(index: VaultIndex, report: ValidationReport) -> None:
    ids = set(index.by_id)

    for obj in index.objects:
        metadata = obj.metadata

        for field_name, expected_type in SCALAR_REFERENCE_FIELDS.items():
            value = metadata.get(field_name)
            if isinstance(value, str) and value:
                _validate_reference(
                    index, ids, value, expected_type, obj.path, field_name, report)

        for field_name, expected_type in LIST_REFERENCE_FIELDS.items():
            values = metadata.get(field_name, [])
            if values is None:
                continue
            if not isinstance(values, list):
                report.errors.append(
                    f"{obj.path}: {field_name} must be a list")
                continue
            for value in values:
                if isinstance(value, str) and value:
                    _validate_reference(
                        index, ids, value, expected_type, obj.path, field_name, report)

        _validate_loose_requirement_ids(index, ids, metadata, obj.path, report)


def _validate_reference(
    index: VaultIndex,
    ids: set[str],
    value: str,
    expected_types: tuple[str, ...],
    path: object,
    field_name: str,
    report: ValidationReport,
) -> None:
    if value not in ids:
        report.errors.append(
            f"{path}: {field_name} references missing id {value!r}")
        return

    actual_type = index.by_id[value].metadata.get("type")
    if actual_type not in expected_types:
        report.errors.append(
            f"{path}: {field_name} references {value!r} with type {actual_type!r}; "
            f"expected one of {expected_types!r}"
        )


def _validate_loose_requirement_ids(
    index: VaultIndex,
    ids: set[str],
    metadata: dict[str, object],
    path: object,
    report: ValidationReport,
) -> None:
    requirements = metadata.get("requirements", [])
    if not isinstance(requirements, list):
        return

    for value in requirements:
        if not isinstance(value, str) or not STABLE_ID_RE.match(value):
            continue
        if value not in ids:
            report.errors.append(
                f"{path}: requirements references missing id {value!r}")
            continue

        required_type = value.split(".", 1)[0]
        actual_type = index.by_id[value].metadata.get("type")
        if actual_type != required_type:
            report.errors.append(
                f"{path}: requirement {value!r} has type {actual_type!r}; expected {required_type!r}"
            )


def _validate_link_id_pairs(index: VaultIndex, report: ValidationReport) -> None:
    for obj in index.objects:
        metadata = obj.metadata
        for _key, (link_field, id_field, expected_types) in LINK_ID_PAIRS.items():
            link_value = metadata.get(link_field)
            id_value = metadata.get(id_field)
            if isinstance(link_value, str) and isinstance(id_value, str) and link_value and id_value:
                _validate_link_id_pair(
                    index, obj.path, link_field, link_value, id_field, id_value, expected_types, report
                )

        for _key, (link_field, id_field, expected_types) in LIST_LINK_ID_PAIRS.items():
            links = metadata.get(link_field)
            ids = metadata.get(id_field)
            if not isinstance(links, list) or not isinstance(ids, list):
                continue
            for position, id_value in enumerate(ids):
                if not isinstance(id_value, str) or position >= len(links):
                    continue
                link_value = links[position]
                if isinstance(link_value, str):
                    _validate_link_id_pair(
                        index,
                        obj.path,
                        link_field,
                        link_value,
                        id_field,
                        id_value,
                        expected_types,
                        report,
                    )


def _validate_link_id_pair(
    index: VaultIndex,
    path: Path,
    link_field: str,
    link_value: str,
    id_field: str,
    id_value: str,
    expected_types: tuple[str, ...],
    report: ValidationReport,
) -> None:
    target = index.by_id.get(id_value)
    if target is None:
        return
    if target.metadata.get("type") not in expected_types:
        return
    link_name = _strip_wikilink(link_value)
    target_name = target.metadata.get("name")
    if isinstance(target_name, str) and link_name and link_name != target_name:
        report.warnings.append(
            f"{path}: {link_field} {link_value!r} does not match {id_field} {id_value!r} "
            f"resolved name {target_name!r}"
        )


def _strip_wikilink(value: str) -> str:
    match = WIKILINK_RE.match(value.strip())
    return match.group(1).strip() if match else value.strip()


def _settings(index: VaultIndex, object_id: str) -> dict[str, Any]:
    obj = index.by_id.get(object_id)
    if obj is None:
        return {}
    settings = obj.metadata.get("settings")
    return settings if isinstance(settings, dict) else {}


def _setting_values(settings: dict[str, Any], key: str) -> set[Any]:
    value = settings.get(key)
    if isinstance(value, list):
        return set(value)
    if isinstance(value, dict):
        return set(value)
    return set()
