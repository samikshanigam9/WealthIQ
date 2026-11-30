from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class CostLogInput(BaseModel):
    run_id: int
    person_id: int | None = None

    agent_name: str
    operation: str | None = None
    model_name: str | None = None

    input_tokens: int = Field(default=0, ge=0)
    output_tokens: int = Field(default=0, ge=0)

    cost_usd: Decimal | None = Field(
        default=None, ge=0
    )

    runtime_seconds: float = Field(default=0, ge=0)

    cache_hit: bool = False


class CostLogOutput(CostLogInput):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CostSummary(BaseModel):
    run_id: int
    event_id: int

    total_input_tokens: int = Field(default=0, ge=0)
    total_output_tokens: int = Field(default=0, ge=0)

    total_cost_usd: Decimal | None = Field(
        default=None, ge=0
    )

    budget_usd: Decimal = Field(
        default=Decimal("2.00"), gt=0
    )

    runtime_seconds: float = Field(default=0, ge=0)

    api_calls: int = Field(default=0, ge=0)
    cache_hits: int = Field(default=0, ge=0)

    cost_per_person_usd: Decimal | None = Field(
        default=None, ge=0
    )

    within_budget: bool | None = None

    agent_breakdown: list[CostLogInput] = Field(
        default_factory=list
    )
