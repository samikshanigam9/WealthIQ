from backend.services.identity_service import (
    normalize_name,
    compare_identity
)

from backend.services.verification_service import (
    verify_evidence,
    verify_record
)

from backend.services.conflict_service import (
    detect_conflicts
)

from backend.agents.verification_agent import (
    VerificationAgent
)


def test_name_normalization():

    assert normalize_name("Mr. Example Person") == (
        "example person"
    )


def test_exact_context_match():

    person = {
        "full_name": "Example Person",
        "company_name": "Example Company",
        "role": "Founder"
    }

    result = compare_identity(person, person)

    assert result["confidence"] == 1.0


def test_no_automatic_merge():

    person = {
        "full_name": "Example Person",
        "company_name": "Example Company",
        "role": "Founder"
    }

    result = compare_identity(person, person)

    assert result["merge_allowed"] is False


def test_conflicting_company():

    first = {
        "full_name": "Example Person",
        "company_name": "Company A"
    }

    second = {
        "full_name": "Example Person",
        "company_name": "Company B"
    }

    result = compare_identity(first, second)

    assert result["conflicting_factors"]
    assert result["merge_allowed"] is False


def test_missing_name():

    result = compare_identity({}, {})

    assert result["status"] == "unverified"


def sample_source():

    return {
        "source_id": 1,
        "url": "https://example.com/test.pdf",
        "pages": [
            {
                "page_number": 1,
                "text": "Example Person sold 1000 shares."
            }
        ]
    }


def sample_evidence():

    return {
        "field": "shares_sold",
        "source_id": 1,
        "source_url": "https://example.com/test.pdf",
        "page_number": 1,
        "supporting_text": (
            "Example Person sold 1000 shares."
        )
    }


def test_existing_evidence():

    result = verify_evidence(
        {"shares_sold": "1000"},
        sample_evidence(),
        [sample_source()]
    )

    assert result["quote_verified"] is True
    assert result["value_matched"] is True


def test_text_match_not_full_verification():

    result = verify_evidence(
        {"shares_sold": "1000"},
        sample_evidence(),
        [sample_source()]
    )

    assert result["verified"] is False


def test_missing_source():

    result = verify_evidence(
        {"shares_sold": "1000"},
        sample_evidence(),
        []
    )

    assert result["quote_verified"] is False


def test_wrong_page():

    evidence = sample_evidence()
    evidence["page_number"] = 99

    result = verify_evidence(
        {"shares_sold": "1000"},
        evidence,
        [sample_source()]
    )

    assert result["quote_verified"] is False


def test_wrong_value():

    result = verify_evidence(
        {"shares_sold": "9000"},
        sample_evidence(),
        [sample_source()]
    )

    assert result["value_matched"] is False


def test_missing_field_evidence():

    result = verify_record(
        {
            "shares_sold": "1000",
            "price_per_share": "200",
            "evidence": [sample_evidence()]
        },
        [sample_source()]
    )

    assert "price_per_share" in result["missing_fields"]


def test_conflicting_amounts():

    first = {
        "full_name": "Example Person",
        "company_name": "Example Company",
        "transaction_type": "ipo_ofs",
        "shares_sold": "1000"
    }

    second = {
        **first,
        "shares_sold": "2000"
    }

    assert len(detect_conflicts([first, second])) == 1


def test_equivalent_numeric_formats():

    first = {
        "full_name": "Example Person",
        "company_name": "Example Company",
        "transaction_type": "ipo_ofs",
        "shares_sold": "1 lakh"
    }

    second = {
        **first,
        "shares_sold": "100000"
    }

    assert detect_conflicts([first, second]) == []


def test_empty_verification():

    result = VerificationAgent().run([], [])

    assert result["status"] == "unverified"
    assert result["records_checked"] == 0


def test_manual_review_required():

    result = VerificationAgent().run(
        [{"full_name": "Example Person"}],
        []
    )

    assert result["requires_manual_review"] is True
