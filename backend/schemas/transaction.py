from datetime import date
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, Field, ConfigDict, model_validator

from backend.schemas.source import EvidenceReference


class TransactionType(str, Enum):
    IPO_OFS = "ipo_ofs"
    ACQUISITION = "acquisition"
    BUYBACK = "buyback"
    SECONDARY_SALE = "secondary_sale"
    EMPLOYEE_EQUITY = "employee_equity"
    OTHER = "other"


class AmountStatus(str, Enum):
    DISCLOSED = "disclosed"
    CALCULATED = "calculated"
    ESTIMATED = "estimated"
    UNKNOWN = "unknown"


class LiquidityStatus(str, Enum):
    REALIZED = "realized"
    EXPECTED = "expected"
    CONDITIONAL = "conditional"
    UNREALIZED = "unrealized"
    UNKNOWN = "unknown"


class TransactionInput(BaseModel):
    event_id: int
    person_id: int

    transaction_type: TransactionType
    transaction_reason: str

    shares_sold: Decimal | None = Field(
        default=None, ge=0
    )

    price_per_share: Decimal | None = Field(
        default=None, ge=0
    )

    amount_min: Decimal | None = Field(
        default=None, ge=0
    )

    amount_max: Decimal | None = Field(
        default=None, ge=0
    )

    currency: str = "INR"

    amount_status: AmountStatus = AmountStatus.UNKNOWN

    calculation_details: str | None = None

    liquidity_status: LiquidityStatus = LiquidityStatus.UNKNOWN

    expected_payment_date: date | None = None
    timing_details: str | None = None

    identity_confidence: float | None = Field(
        default=None, ge=0, le=1
    )

    evidence: list[EvidenceReference] = Field(
        default_factory=list
    )

    @model_validator(mode="after")
    def validate_amount_range(self):
        if (
            self.amount_min is not None
            and self.amount_max is not None
            and self.amount_min > self.amount_max
        ):
            raise ValueError(
                "Minimum amount cannot exceed maximum amount"
            )

        if self.amount_status == AmountStatus.UNKNOWN:
            if self.amount_min is not None or self.amount_max is not None:
                raise ValueError(
                    "Unknown amounts must remain null"
                )
        else:
            if self.amount_min is None or self.amount_max is None:
                raise ValueError(
                    "Known amounts require a minimum and maximum"
                )

            if not self.evidence:
                raise ValueError(
                    "Financial amounts require supporting evidence"
                )

        if self.amount_status in (
            AmountStatus.CALCULATED,
            AmountStatus.ESTIMATED
        ) and not self.calculation_details:
            raise ValueError(
                "Calculated or estimated amounts require working"
            )

        return self


class TransactionOutput(TransactionInput):
    id: int

    model_config = ConfigDict(from_attributes=True)
