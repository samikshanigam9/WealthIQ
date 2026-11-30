from backend.services.live_guard import authorize_operation

import httpx

from backend.config import settings


SEARCH_ENDPOINT = "https://api.tavily.com/search"


def search_web(
    query: str,
    max_results: int = 5
) -> list[dict]:

    if not settings.SEARCH_API_KEY:
        raise RuntimeError(
            "SEARCH_API_KEY is not configured"
        )

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    payload = {
        "query": query,
        "search_depth": "basic",
        "max_results": min(max(max_results, 1), 10),
        "include_answer": False,
        "include_raw_content": False
    }

    headers = {
        "Authorization": f"Bearer {settings.SEARCH_API_KEY}",
        "Content-Type": "application/json"
    }

    authorize_operation("search")

    with httpx.Client(
        timeout=settings.REQUEST_TIMEOUT_SECONDS
    ) as client:

        response = client.post(
            SEARCH_ENDPOINT,
            json=payload,
            headers=headers
        )

        response.raise_for_status()

        data = response.json()

    return [
        {
            "title": result.get("title", ""),
            "url": result.get("url", ""),
            "snippet": result.get("content", ""),
            "search_score": result.get("score")
        }
        for result in data.get("results", [])
        if result.get("url")
    ]



def build_event_queries(
    company_name: str,
    event_type: str,
    event_name: str
) -> list[str]:

    if event_type == "ipo":
        topics = [
            "final prospectus selling shareholders OFS",
            "final offer price offer for sale",
            "IPO allotment listing",
            "SEBI final prospectus"
        ]

    elif event_type == "buyback":
        topics = [
            "post buyback public announcement",
            "promoter shares accepted buyback",
            "Regulation 29 disclosure shares sold buyback",
            "buyback letter of offer settlement payment"
        ]

    elif event_type == "secondary_sale":
        topics = [
            "promoter share sale Regulation 29 disclosure",
            "promoter block deal shares sold consideration",
            "promoter stake sale exchange filing",
            "promoter share sale transaction completion"
        ]

    else:
        topics = [
            "official transaction disclosure",
            "individual shareholder consideration",
            "transaction completion payment",
            "exchange filing"
        ]

    return [
        f"{company_name} {event_name} {topic}"
        for topic in topics
    ]
