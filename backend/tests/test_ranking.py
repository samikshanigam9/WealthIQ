from backend.services.ranking_service import (
    calculate_evidence_score,
    calculate_research_score
)

from backend.services.brief_service import (
    generate_rm_brief
)

from backend.agents.ranking_agent import (
    RankingAgent
)


def sample_financial_result():

    return {
        "record": {
            "full_name": "Example Person",
            "company_name": "Example Company",
            "role": "Founder"
        },
        "calculation": {
            "amount_status": "calculated",
            "amount_display": "INR 2 crore"
        },
        "liquidity": {
            "liquidity_status": "expected"
        }
    }


def sample_verification():

    return {
        "status": "partially_verified",
        "matched_fields": [
            "full_name",
            "company_name",
            "role"
        ],
        "missing_fields": [],
        "evidence": [
            {
                "source_url": "https://example.com/filing",
                "quote_verified": True,
                "value_matched": True
            }
        ]
    }


def test_complete_evidence_score():

    assert calculate_evidence_score(
        sample_verification()
    ) == 100


def test_empty_evidence_score():

    assert calculate_evidence_score({}) == 0


def test_partial_evidence_score():

    result = calculate_evidence_score({
        "matched_fields": ["full_name"],
        "missing_fields": ["role"]
    })

    assert result == 50


def test_research_score_range():

    result = calculate_research_score(
        sample_financial_result(),
        sample_verification()
    )

    assert 0 <= result["score"] <= 100


def test_conflict_penalty():

    normal = calculate_research_score(
        sample_financial_result(),
        sample_verification()
    )

    conflicted = calculate_research_score(
        sample_financial_result(),
        sample_verification(),
        has_conflict=True
    )

    assert conflicted["score"] < normal["score"]


def test_brief_generation():

    brief = generate_rm_brief(
        sample_financial_result(),
        sample_verification()
    )

    assert "Example Person" in brief["summary"]
    assert "INR 2 crore" in brief["summary"]


def test_brief_contains_uncertainty():

    brief = generate_rm_brief(
        sample_financial_result(),
        sample_verification()
    )

    assert "Not verified" in brief["summary"]
    assert brief["requires_manual_review"] is True


def test_brief_contains_sources():

    brief = generate_rm_brief(
        sample_financial_result(),
        sample_verification()
    )

    assert len(brief["source_urls"]) == 1


def test_unsupported_name_not_displayed():

    brief = generate_rm_brief(
        sample_financial_result(),
        {}
    )

    assert "Unverified participant" in brief["summary"]


def test_empty_ranking():

    result = RankingAgent().run([], {})

    assert result["total_records"] == 0


def test_ranked_record():

    result = RankingAgent().run(
        [sample_financial_result()],
        {
            "results": [
                {
                    "record_index": 0,
                    "verification": sample_verification()
                }
            ],
            "conflicts": []
        }
    )

    assert result["total_records"] == 1

    assert result["ranked_records"][0]["rank"] == 1


def test_missing_identity_excluded():

    result = RankingAgent().run(
        [sample_financial_result()],
        {
            "results": [
                {
                    "record_index": 0,
                    "verification": {}
                }
            ]
        }
    )

    assert result["total_records"] == 0


def test_ranked_records_require_review():

    result = RankingAgent().run(
        [sample_financial_result()],
        {
            "results": [
                {
                    "record_index": 0,
                    "verification": sample_verification()
                }
            ]
        }
    )

    assert result["ranked_records"][0][
        "requires_manual_review"
    ] is True
