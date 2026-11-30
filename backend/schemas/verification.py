from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ConfigDict

from backend.schemas.source import EvidenceReference


class FlagType(str, Enum):
    MISSING_EVIDENCE = "missing_evidence"
    CONFLICTING_SOURCES = "conflicting_sources"
    AMBIGUOUS_IDENTITY = "ambiguous_identity"
    UNSUPPORTED_AMOUNT = "unsupported_amount"
    INVALID_CALCULATION = "invalid_calculation"
    OUTDATED_SOURCE = "outdated_source"
    UNCERTAIN_TIMING = "uncertain_timing"
    DUPLICATE_RECORD = "duplicate_record"
    OTHER = "other"


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class VerificationStatus(str, Enum):
    VERIFIED = "verified"
    PARTIALLY_VERIFIED = "partially_verified"
    UNVERIFIED = "unverified"
    REJECTED = "rejected"


class VerificationFlagInput(BaseModel):
    run_id: int
    person_id: int | None = None

    flag_type: FlagType
    severity: Severity = Severity.MEDIUM

    description: str = Field(min_length=1)

    evidence: list[EvidenceReference] = Field(
        default_factory=list
    )

    resolved: bool = False


class VerificationFlagOutput(VerificationFlagInput):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class VerificationResult(BaseModel):
    status: VerificationStatus = VerificationStatus.UNVERIFIED

    claims_checked: int = Field(default=0, ge=0)
    claims_verified: int = Field(default=0, ge=0)
    claims_rejected: int = Field(default=0, ge=0)

    flags: list[VerificationFlagInput] = Field(
        default_factory=list
    )

    requires_manual_review: bool = True

    verification_notes: list[str] = Field(
        default_factory=list
    )
