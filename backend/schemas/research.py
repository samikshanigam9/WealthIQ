from datetime import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, Field

from backend.schemas.event import EventInput
from backend.schemas.person import PersonInput, IdentityResolution
from backend.schemas.transaction import TransactionInput
from backend.schemas.source import EvidenceReference


class ResearchStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    PARTIAL = "partial"
    FAILED = "failed"


class ResearchStage(str, Enum):
    EVENT_INTAKE = "event_intake"
    SOURCE_DISCOVERY = "source_discovery"
    DATA_EXTRACTION = "data_extraction"
    IDENTITY_RESOLUTION = "identity_resolution"
    FINANCIAL_CALCULATION = "financial_calculation"
    VERIFICATION = "verification"
    RANKING = "ranking"
    BRIEF_GENERATION = "brief_generation"
    COMPLETED = "completed"


class ResearchRequest(BaseModel):
    event: EventInput
    force_refresh: bool = False

    max_sources: int = Field(
        default=10, ge=1, le=20
    )

    max_follow_up_depth: int = Field(
        default=2, ge=0, le=2
    )


class RankedPerson(BaseModel):
    rank: int = Field(ge=1)

    person: PersonInput
    identity: IdentityResolution

    transactions: list[TransactionInput] = Field(
        default_factory=list
    )

    ranking_score: float | None = Field(
        default=None, ge=0, le=100
    )

    ranking_reason: str

    rm_brief: str

    evidence: list[EvidenceReference] = Field(
        default_factory=list
    )

    warnings: list[str] = Field(
        default_factory=list
    )


class ResearchResult(BaseModel):
    run_id: int
    event_id: int

    status: ResearchStatus
    current_stage: ResearchStage | None = None

    ranked_people: list[RankedPerson] = Field(
        default_factory=list
    )

    sources_reviewed: int = Field(default=0, ge=0)

    total_input_tokens: int = Field(default=0, ge=0)
    total_output_tokens: int = Field(default=0, ge=0)

    total_cost_usd: Decimal | None = Field(
        default=None, ge=0
    )

    runtime_seconds: float = Field(default=0, ge=0)

    cache_hit: bool = False

    started_at: datetime
    completed_at: datetime | None = None

    warnings: list[str] = Field(
        default_factory=list
    )

    error_message: str | None = None
