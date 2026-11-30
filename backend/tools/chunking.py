FINANCIAL_KEYWORDS = [
    "selling shareholder",
    "offer for sale",
    "promoter",
    "shares offered",
    "offer price",
    "consideration",
    "acquisition",
    "buyback",
    "tender offer",
    "share purchase",
    "payment",
    "settlement",
    "employee stock",
    "equity shares",
    "proceeds",
    "completion"
]


def split_text(
    text: str,
    chunk_size: int = 4000,
    overlap: int = 400
) -> list[str]:

    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk configuration")

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunks.append(text[start:end])

        if end == len(text):
            break

        start = end - overlap

    return chunks


def score_chunk(
    text: str,
    keywords=None
) -> int:

    keywords = keywords or FINANCIAL_KEYWORDS
    normalized = text.lower()

    return sum(
        min(normalized.count(keyword.lower()), 3)
        for keyword in keywords
    )


def prepare_chunks(
    source: dict,
    max_chunks: int = 4
) -> list[dict]:

    pages = source.get("pages") or [
        {
            "page_number": None,
            "text": source.get("full_text", "")
        }
    ]

    chunks = []

    for page in pages:

        for text in split_text(page["text"]):

            score = score_chunk(text)

            chunks.append({
                "source_id": source.get("source_id"),
                "source_url": source["url"],
                "page_number": page.get("page_number"),
                "text": text,
                "relevance_score": score
            })

    chunks.sort(
        key=lambda item: item["relevance_score"],
        reverse=True
    )

    return chunks[:max_chunks]
