from datetime import datetime, timezone

from sqlalchemy import (
    Column, Integer, String, Text, Date,
    DateTime, Numeric, Boolean, ForeignKey, JSON
)

from backend.database.connection import Base


def utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False)
    event_name = Column(String(255), nullable=False)
    event_type = Column(String(50), nullable=False)
    event_date = Column(Date)
    status = Column(String(50), default="unknown")
    description = Column(Text)
    created_at = Column(DateTime, default=utc_now)


class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    title = Column(String(500), nullable=False)
    url = Column(Text, nullable=False)
    source_type = Column(String(100))
    published_date = Column(Date)
    content_hash = Column(String(64))
    retrieved_at = Column(DateTime, default=utc_now)


class Person(Base):
    __tablename__ = "people"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(255), nullable=False)
    company_name = Column(String(255))
    role = Column(String(255))
    normalized_name = Column(String(255), index=True)
    aliases = Column(JSON)
    created_at = Column(DateTime, default=utc_now)


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    person_id = Column(Integer, ForeignKey("people.id"), nullable=False)
    transaction_type = Column(String(100))
    transaction_reason = Column(Text)

    shares_sold = Column(Numeric(22, 4))
    price_per_share = Column(Numeric(18, 4))
    amount_min = Column(Numeric(24, 2))
    amount_max = Column(Numeric(24, 2))

    currency = Column(String(10), default="INR")
    amount_status = Column(String(50), default="unknown")
    calculation_details = Column(Text)

    liquidity_status = Column(String(50))
    expected_payment_date = Column(Date)
    timing_details = Column(Text)

    identity_confidence = Column(Numeric(5, 4))
    evidence = Column(JSON)
    created_at = Column(DateTime, default=utc_now)


class ResearchRun(Base):
    __tablename__ = "research_runs"

    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    status = Column(String(50), default="pending")
    current_stage = Column(String(100))
    result = Column(JSON)
    error_message = Column(Text)
    cache_hit = Column(Boolean, default=False)
    started_at = Column(DateTime, default=utc_now)
    completed_at = Column(DateTime)
    runtime_seconds = Column(Numeric(12, 3))


class CostLog(Base):
    __tablename__ = "cost_logs"

    id = Column(Integer, primary_key=True)
    run_id = Column(Integer, ForeignKey("research_runs.id"), nullable=False)
    person_id = Column(Integer, ForeignKey("people.id"))
    agent_name = Column(String(100), nullable=False)
    operation = Column(String(100))
    model_name = Column(String(100))
    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    cost_usd = Column(Numeric(14, 8))
    runtime_seconds = Column(Numeric(12, 3))
    cache_hit = Column(Boolean, default=False)
    created_at = Column(DateTime, default=utc_now)


class CacheEntry(Base):
    __tablename__ = "cache_entries"

    id = Column(Integer, primary_key=True)
    cache_key = Column(String(255), unique=True, nullable=False)
    cached_data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=utc_now)
    expires_at = Column(DateTime)


class VerificationFlag(Base):
    __tablename__ = "verification_flags"

    id = Column(Integer, primary_key=True)
    run_id = Column(Integer, ForeignKey("research_runs.id"), nullable=False)
    person_id = Column(Integer, ForeignKey("people.id"))
    flag_type = Column(String(100), nullable=False)
    severity = Column(String(30), default="medium")
    description = Column(Text, nullable=False)
    evidence = Column(JSON)
    resolved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=utc_now)
