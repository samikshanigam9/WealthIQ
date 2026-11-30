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

    queries = [
        f"{company_name} {event_name} official announcement"
    ]

    if event_type == "ipo":

        queries.extend([
            f"{company_name} IPO RHP selling shareholders OFS",
            f"{company_name} IPO prospectus site:sebi.gov.in",
            f"{company_name} IPO final offer price"
        ])

    elif event_type == "acquisition":

        queries.extend([
            f"{company_name} acquisition official consideration",
            f"{company_name} acquisition shareholder payout filing"
        ])

    elif event_type == "buyback":

        queries.extend([
            f"{company_name} buyback letter of offer",
            f"{company_name} buyback acceptance exchange filing"
        ])

    else:

        queries.extend([
            f"{company_name} {event_name} exchange filing",
            f"{company_name} {event_name} transaction consideration"
        ])

    return list(dict.fromkeys(queries))
