from enum import Enum

from pydantic import BaseModel, Field, ConfigDict

from backend.schemas.source import EvidenceReference


class IdentityStatus(str, Enum):
    CONFIRMED = "confirmed"
    PROBABLE = "probable"
    AMBIGUOUS = "ambiguous"
    UNVERIFIED = "unverified"


class PersonInput(BaseModel):
    full_name: str = Field(min_length=2, max_length=255)
    company_name: str | None = None
    role: str | None = None
    normalized_name: str | None = None

    aliases: list[str] = Field(default_factory=list)

    evidence: list[EvidenceReference] = Field(
        default_factory=list
    )


class PersonOutput(PersonInput):
    id: int

    model_config = ConfigDict(from_attributes=True)


class IdentityResolution(BaseModel):
    original_name: str
    matched_person_id: int | None = None
    matched_name: str | None = None

    identity_status: IdentityStatus = IdentityStatus.UNVERIFIED

    confidence_score: float | None = Field(
        default=None,
        ge=0,
        le=1
    )

    matching_factors: list[str] = Field(
        default_factory=list
    )

    conflicting_factors: list[str] = Field(
        default_factory=list
    )

    reasoning: str

    evidence: list[EvidenceReference] = Field(
        default_factory=list
    )

    requires_manual_review: bool = True
