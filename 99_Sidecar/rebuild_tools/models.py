"""Pydantic and dataclass models contracts events campaign rubric."""
from dataclasses import dataclass, field
from typing import Any, Literal
from pydantic import BaseModel, Field, field_validator

class ExportFlags(BaseModel):
    bespoke: bool = True
    voyage: bool = False

class CorpusObject(BaseModel):
    id: str
    type: str
    name: str
    status: Literal["draft", "ready"]
    known: bool = True
    export: ExportFlags = Field(default_factory=ExportFlags)
    tags: list[str] = Field(default_factory=list)
    origin: str | None = None
    formerName: str | None = None

    @field_validator("id")
    @classmethod
    def id_has_prefix(cls, value):
        if "." not in value:
            raise ValueError("id needs type prefix")
        return value

class Event(BaseModel):
    kind: str
    actorId: str = ""
    sceneId: str = ""
    deltas: list[dict[str, Any]] = Field(default_factory=list)
    clockChanges: dict[str, int] = Field(default_factory=dict)
    factIds: list[str] = Field(default_factory=list)
    validatorStatus: Literal["proposed", "accepted", "rejected", "repaired"] = "proposed"
    repairAttempts: int = 0
    roll: dict[str, Any] | None = None

class ChainStep(BaseModel):
    questId: str
    graphId: str
    seed: int

class ActiveQuest(BaseModel):
    questId: str
    graphId: str
    nodeId: str
    seed: int
    step: int = 0
    path: list[str] = Field(default_factory=list)
    chainPlan: list[ChainStep] | None = None
    chainIndex: int | None = None

    @field_validator("questId")
    @classmethod
    def quest_prefix(cls, value):
        if not value.startswith("quest."):
            raise ValueError("questId needs quest prefix")
        return value

    @field_validator("graphId")
    @classmethod
    def graph_prefix(cls, value):
        if not value.startswith("quest_branch."):
            raise ValueError("graphId needs quest_branch prefix")
        return value

class CampaignState(BaseModel):
    clocks: dict[str, int] = Field(default_factory=lambda: {"heat": 0, "toxicity": 0})
    discoveredIds: list[str] = Field(default_factory=list)
    suspectedIds: list[str] = Field(default_factory=list)
    standing: dict[str, int] = Field(default_factory=dict)
    debts: list[dict[str, Any]] = Field(default_factory=list)
    resources: dict[str, int] = Field(default_factory=dict)
    triggerCooldowns: dict[str, int] = Field(default_factory=dict)
    activeQuest: ActiveQuest | None = None
    eventLog: list[Event] = Field(default_factory=list)

@dataclass
class RubricScore:
    object_id: str
    criteria: dict[str, int] = field(default_factory=dict)

    @property
    def average(self):
        return sum(self.criteria.values()) / len(self.criteria) if self.criteria else 0

    @property
    def accept(self):
        return self.average >= 2.0 and all(v > 0 for v in self.criteria.values())

@dataclass
class Branch:
    next_node: str
    condition: dict[str, Any] | None = None
    clock: dict[str, Any] | None = None
