import pytest

from decimal import Decimal
from pydantic import ValidationError

from backend.schemas.event import EventInput
from backend.schemas.source import EvidenceReference
from backend.schemas.person import IdentityResolution
from backend.schemas.transaction import TransactionInput
from backend.schemas.research import ResearchRequest
from backend.schemas.cost import CostSummary
from backend.schemas.verification import VerificationResult


def test_valid_event():
    event = EventInput(
        company_name="Example Technologies",
        event_name="Example IPO",
        event_type="ipo"
    )

    assert event.event_type.value == "ipo"


def test_invalid_event_type():
    with pytest.raises(ValidationError):
        EventInput(
            company_name="Example Technologies",
            event_name="Example Event",
            event_type="invalid"
        )


def test_invalid_source_url():
    with pytest.raises(ValidationError):
        EvidenceReference(
            source_url="invalid-url",
            claim="Example claim",
            supporting_text="Example evidence"
        )


def test_identity_confidence_range():
    with pytest.raises(ValidationError):
        IdentityResolution(
            original_name="Example Person",
            confidence_score=1.5,
            reasoning="Example matching logic"
        )


def test_unknown_transaction_amount():
    transaction = TransactionInput(
        event_id=1,
        person_id=1,
        transaction_type="ipo_ofs",
        transaction_reason="Example shareholder sale"
    )

    assert transaction.amount_min is None
    assert transaction.amount_max is None


def test_invalid_financial_range():
    with pytest.raises(ValidationError):
        TransactionInput(
            event_id=1,
            person_id=1,
            transaction_type="ipo_ofs",
            transaction_reason="Example transaction",
            amount_min=Decimal("200000"),
            amount_max=Decimal("100000"),
            amount_status="estimated"
        )


def test_unsupported_financial_amount():
    with pytest.raises(ValidationError):
        TransactionInput(
            event_id=1,
            person_id=1,
            transaction_type="ipo_ofs",
            transaction_reason="Example transaction",
            amount_min=Decimal("100000"),
            amount_max=Decimal("200000"),
            amount_status="estimated"
        )


def test_research_depth_limit():
    with pytest.raises(ValidationError):
        ResearchRequest(
            event=EventInput(
                company_name="Example Technologies",
                event_name="Example IPO",
                event_type="ipo"
            ),
            max_follow_up_depth=10
        )


def test_negative_cost():
    with pytest.raises(ValidationError):
        CostSummary(
            run_id=1,
            event_id=1,
            total_cost_usd=Decimal("-1")
        )


def test_default_budget():
    summary = CostSummary(
        run_id=1,
        event_id=1
    )

    assert summary.budget_usd == Decimal("2.00")


def test_default_verification():
    result = VerificationResult()

    assert result.status.value == "unverified"
    assert result.requires_manual_review is True
