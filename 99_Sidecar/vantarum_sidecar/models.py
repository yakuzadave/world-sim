from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


ObjectType = Literal[
    "config",
    "resource",
    "attribute",
    "skill",
    "ability",
    "trigger",
    "faction",
    "realm",
    "region",
    "location",
    "trait",
    "item",
    "npc",
    "campaign",
    "session",
    "event",
    "index",
    "template",
]

Status = Literal["draft", "ready", "deprecated"]


class ExportFlags(BaseModel):
    model_config = ConfigDict(extra="forbid")

    voyage: bool = True
    bespoke: bool = True


class BaseNote(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    type: ObjectType
    name: str
    status: Status = "draft"
    known: bool = False
    export: ExportFlags = Field(default_factory=ExportFlags)
    tags: list[str] = Field(default_factory=list)


class ConfigNote(BaseNote):
    type: Literal["config"]


class ResourceNote(BaseNote):
    type: Literal["resource"]
    initialValue: int
    maxValue: int
    rechargeRate: int | float
    restRechargeMultiplier: int | float
    color: str
    gainPerLevel: int | float
    isHealth: bool
    resourceClass: str = "character_resource"


class AttributeNote(BaseNote):
    type: Literal["attribute"]
    displayName: str | None = None
    shortName: str | None = None
    defaultValue: int = 3
    maxStartingValue: int = 5
    lowThreshold: int = 2
    modifiesResource: str | None = None
    modifiesResourceId: str | None = None
    modifierAmount: int = 1


class SkillNote(BaseNote):
    type: Literal["skill"]
    skillType: Literal["combat", "utility"]
    attribute: str
    attributeId: str | None = None
    startingItems: list[str] = Field(default_factory=list)


class AbilityNote(BaseNote):
    type: Literal["ability"]
    description: str = ""
    requirements: list[str] = Field(default_factory=list)
    bonus: int | float = 0
    cooldown: int | float = 0


class TriggerNote(BaseNote):
    type: Literal["trigger"]
    conditions: list[str] = Field(default_factory=list)
    effects: list[str] = Field(default_factory=list)
    script: str = ""
    recurring: bool = False


class FactionNote(BaseNote):
    type: Literal["faction"]
    factionType: Literal["major", "minor"]
    basicInfo: str = ""
    baseLocation: str = ""
    baseLocationId: str = ""
    leader: str = ""
    leaderId: str = ""
    values: list[str] = Field(default_factory=list)
    conflicts: list[str] = Field(default_factory=list)
    conflictIds: list[str] = Field(default_factory=list)
    signature: str = ""
    hiddenInfo: str = ""


class RealmNote(BaseNote):
    type: Literal["realm"]
    basicInfo: str = ""


class RegionNote(BaseNote):
    type: Literal["region"]
    basicInfo: str = ""
    x: int | float = 0
    y: int | float = 0
    realm: str = ""
    realmId: str = ""
    factions: list[str] = Field(default_factory=list)
    factionIds: list[str] = Field(default_factory=list)
    hiddenInfo: str = ""
    imageUrl: str = ""


class LocationNote(BaseNote):
    type: Literal["location"]
    basicInfo: str = ""
    x: int | float = 0
    y: int | float = 0
    radius: int | float = 10
    region: str = ""
    regionId: str = ""
    complexityType: str = "complex"
    detailType: str = "detailed"
    areas: dict[str, Any] = Field(default_factory=dict)
    factions: list[str] = Field(default_factory=list)
    factionIds: list[str] = Field(default_factory=list)
    visualTags: list[str] = Field(default_factory=list)
    hiddenInfo: str = ""


class TraitNote(BaseNote):
    type: Literal["trait"]
    category: str = "background"
    requirements: list[str] = Field(default_factory=list)
    effects: list[str] = Field(default_factory=list)


class ItemNote(BaseNote):
    type: Literal["item"]
    itemType: str = "gear"
    cost: int | float = 0
    rarity: str = "common"
    effects: list[str] = Field(default_factory=list)


class NpcNote(BaseNote):
    type: Literal["npc"]
    role: str = ""
    faction: str = ""
    factionId: str = ""
    location: str = ""
    locationId: str = ""
    hiddenInfo: str = ""


class CampaignNote(BaseNote):
    type: Literal["campaign"]
    currentRegion: str = ""
    currentRegionId: str = ""
    activeFactionIds: list[str] = Field(default_factory=list)
    clocks: dict[str, Any] = Field(default_factory=dict)


class SessionNote(BaseNote):
    type: Literal["session"]
    campaign: str = ""
    campaignId: str = ""
    sessionNumber: int = 0
    date: str = ""
    discoveredIds: list[str] = Field(default_factory=list)


class EventNote(BaseNote):
    type: Literal["event"]
    eventType: str = ""
    relatedIds: list[str] = Field(default_factory=list)


class IndexNote(BaseNote):
    type: Literal["index"]


class TemplateNote(BaseNote):
    type: Literal["template"]


MODEL_BY_TYPE = {
    "config": ConfigNote,
    "resource": ResourceNote,
    "attribute": AttributeNote,
    "skill": SkillNote,
    "ability": AbilityNote,
    "trigger": TriggerNote,
    "faction": FactionNote,
    "realm": RealmNote,
    "region": RegionNote,
    "location": LocationNote,
    "trait": TraitNote,
    "item": ItemNote,
    "npc": NpcNote,
    "campaign": CampaignNote,
    "session": SessionNote,
    "event": EventNote,
    "index": IndexNote,
    "template": TemplateNote,
}
