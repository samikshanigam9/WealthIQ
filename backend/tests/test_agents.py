import json

from backend.tools.chunking import (
    split_text,
    score_chunk,
    prepare_chunks
)

from backend.agents.extraction_agent import (
    validate_quote,
    validate_record,
    ExtractionAgent
)

from backend.agents.followup_agent import FollowUpAgent


def test_chunking():

    chunks = split_text(
        "a" * 10000,
        chunk_size=4000,
        overlap=400
    )

    assert len(chunks) == 3


def test_financial_keyword_scoring():

    score = score_chunk(
        "selling shareholder offer for sale"
    )

    assert score > 0


def test_chunk_page_reference():

    source = {
        "url": "https://example.com/test.pdf",
        "source_id": 1,
        "pages": [
            {
                "page_number": 10,
                "text": "Offer for sale"
            }
        ]
    }

    chunks = prepare_chunks(source)

    assert chunks[0]["page_number"] == 10


def test_valid_quote():

    assert validate_quote(
        "Offer for sale",
        "The document contains an offer for sale."
    )


def test_fabricated_quote():

    assert not validate_quote(
        "Unsupported financial amount",
        "The company issued a public announcement."
    )


def test_missing_identity_evidence():

    record = {
        "full_name": "Synthetic Person",
        "evidence": []
    }

    chunk = {
        "text": "Example document",
        "source_url": "https://example.com"
    }

    assert validate_record(record, chunk) is None


def test_unsupported_amount_removed():

    record = {
        "full_name": "Synthetic Person",
        "disclosed_amount": "1000000",
        "evidence": [
            {
                "field": "full_name",
                "quote": "Synthetic Person"
            }
        ]
    }

    chunk = {
        "text": "Synthetic Person was named.",
        "source_url": "https://example.com"
    }

    result = validate_record(record, chunk)

    assert result["disclosed_amount"] is None
    assert result["verification_status"] == "unverified"


class MockLLM:

    def generate_json(self, **kwargs):

        return {
            "data": {
                "records": [
                    {
                        "full_name": "Synthetic Person",
                        "evidence": [
                            {
                                "field": "full_name",
                                "quote": "Synthetic Person"
                            }
                        ]
                    }
                ],
                "missing_information": [],
                "warnings": []
            },
            "usage": {
                "model": "mock-model",
                "input_tokens": 100,
                "output_tokens": 50,
                "runtime_seconds": 0.01
            },
            "error": None
        }


def test_extraction_with_mock_llm():

    agent = ExtractionAgent(MockLLM())

    result = agent.run(
        {
            "company_name": "Synthetic Company"
        },
        [
            {
                "url": "https://example.com",
                "full_text": (
                    "Synthetic Person was a "
                    "selling shareholder."
                )
            }
        ]
    )

    assert len(result["records"]) == 1
    assert result["records"][0]["full_name"] == (
        "Synthetic Person"
    )


def test_follow_up_without_gaps():

    agent = FollowUpAgent(MockLLM())

    result = agent.run(
        {"company_name": "Synthetic Company"},
        []
    )

    assert result["queries"] == []
