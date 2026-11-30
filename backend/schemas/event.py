from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, HttpUrl


class EventType(str, Enum):
    IPO = "ipo"
    ACQUISITION = "acquisition"
    BUYBACK = "buyback"
    SECONDARY_SALE = "secondary_sale"
    OTHER = "other"


class EventStatus(str, Enum):
    ANNOUNCED = "announced"
    COMPLETED = "completed"
    PENDING = "pending"
    CANCELLED = "cancelled"
    UNKNOWN = "unknown"


class EventInput(BaseModel):
    company_name: str = Field(min_length=2, max_length=255)
    event_name: str = Field(min_length=2, max_length=255)
    event_type: EventType
    event_date: date | None = None
    source_url: HttpUrl | None = None
    description: str | None = None


class EventOutput(EventInput):
    id: int
    status: EventStatus = EventStatus.UNKNOWN

    model_config = {
        "from_attributes": True
    }
