from urllib.parse import urlsplit


OFFICIAL_DOMAINS = {
    "sebi.gov.in",
    "nseindia.com",
    "bseindia.com"
}

NEWS_DOMAINS = {
    "economictimes.indiatimes.com",
    "livemint.com",
    "business-standard.com",
    "moneycontrol.com"
}


def matches_domain(hostname, domains):

    return any(
        hostname == domain
        or hostname.endswith("." + domain)
        for domain in domains
    )


def classify_source(
    url: str,
    approved_company_hosts=None
):

    hostname = urlsplit(url).hostname or ""

    if matches_domain(hostname, OFFICIAL_DOMAINS):
        return "regulatory_filing", 100

    if matches_domain(
        hostname, approved_company_hosts or set()
    ):
        return "company_announcement", 90

    if matches_domain(hostname, NEWS_DOMAINS):
        return "news_article", 60

    return "other", 20


def rank_sources(
    results: list[dict],
    approved_company_hosts=None
) -> list[dict]:

    ranked = []
    seen_urls = set()

    for result in results:

        url = result.get("url", "")

        if not url or url in seen_urls:
            continue

        seen_urls.add(url)

        source_type, priority = classify_source(
            url, approved_company_hosts
        )

        ranked.append({
            **result,
            "source_type": source_type,
            "priority": priority
        })

    return sorted(
        ranked,
        key=lambda item: (
            item["priority"],
            item.get("search_score") or 0
        ),
        reverse=True
    )
