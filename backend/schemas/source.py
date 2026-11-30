from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, Field, HttpUrl


class SourceType(str, Enum):
    REGULATORY_FILING = "regulatory_filing"
    STOCK_EXCHANGE = "stock_exchange"
    COMPANY_ANNOUNCEMENT = "company_announcement"
    PROSPECTUS = "prospectus"
    ANNUAL_REPORT = "annual_report"
    NEWS_ARTICLE = "news_article"
    OTHER = "other"


class SourceInput(BaseModel):
    title: str = Field(min_length=2, max_length=500)
    url: HttpUrl
    source_type: SourceType
    published_date: date | None = None
    content_hash: str | None = None


class SourceOutput(SourceInput):
    id: int
    event_id: int
    retrieved_at: datetime

    model_config = {
        "from_attributes": True
    }


class EvidenceReference(BaseModel):
    source_id: int | None = None
    source_url: HttpUrl
    claim: str = Field(min_length=1)
    supporting_text: str = Field(min_length=1)
    page_number: int | None = Field(default=None, ge=1)
    section: str | None = None
    verified: bool = False
