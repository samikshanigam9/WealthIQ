import pytest

from backend.tools.html_parser import parse_html
from backend.tools.source_ranker import (
    classify_source,
    rank_sources
)
from backend.tools.document_fetcher import validate_url
from backend.tools.search_tool import build_event_queries


def test_html_parser():

    content = b"""
    <html>
    <head><title>Test Document</title></head>
    <body><article>Financial event</article></body>
    </html>
    """

    result = parse_html(content)

    assert result["title"] == "Test Document"
    assert "Financial event" in result["full_text"]


def test_official_source_priority():

    source_type, score = classify_source(
        "https://www.sebi.gov.in/example.pdf"
    )

    assert source_type == "regulatory_filing"
    assert score == 100


def test_fake_official_domain():

    source_type, score = classify_source(
        "https://sebi.gov.in.example.com/file.pdf"
    )

    assert score == 20


def test_duplicate_sources():

    results = [
        {"url": "https://www.sebi.gov.in/test.pdf"},
        {"url": "https://www.sebi.gov.in/test.pdf"}
    ]

    assert len(rank_sources(results)) == 1


def test_source_order():

    results = [
        {"url": "https://example.com/article"},
        {"url": "https://www.sebi.gov.in/test.pdf"}
    ]

    ranked = rank_sources(results)

    assert ranked[0]["priority"] == 100


def test_http_url_rejected():

    with pytest.raises(ValueError):
        validate_url("http://www.sebi.gov.in")


def test_unapproved_host_rejected():

    with pytest.raises(ValueError):
        validate_url("https://example.com")


def test_ipo_queries():

    queries = build_event_queries(
        "Example Company",
        "ipo",
        "Example IPO"
    )

    assert any("OFS" in query for query in queries)


def test_buyback_queries():

    queries = build_event_queries(
        "Example Company",
        "buyback",
        "Example Buyback"
    )

    assert any(
        "letter of offer" in query
        for query in queries
    )
