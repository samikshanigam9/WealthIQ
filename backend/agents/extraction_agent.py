import json

from backend.tools.chunking import prepare_chunks
from backend.prompts.financial_extraction import (
    EXTRACTION_SYSTEM_PROMPT
)


ALLOWED_FIELDS = {
    "full_name",
    "company_name",
    "role",
    "transaction_type",
    "transaction_reason",
    "shares_sold",
    "price_per_share",
    "disclosed_amount",
    "currency",
    "timing_text",
    "transaction_status"
}


def normalize_text(text: str) -> str:

    return " ".join(text.split()).casefold()


def validate_quote(
    quote: str,
    document_text: str
) -> bool:

    if not isinstance(quote, str) or not quote.strip():
        return False

    return (
        normalize_text(quote)
        in normalize_text(document_text)
    )


def validate_record(
    record: dict,
    chunk: dict
) -> dict | None:

    if not isinstance(record, dict):
        return None

    evidence = []
    supported_fields = set()

    for item in record.get("evidence") or []:

        if not isinstance(item, dict):
            continue

        field = item.get("field")
        quote = item.get("quote", "")

        if field not in ALLOWED_FIELDS:
            continue

        if not validate_quote(quote, chunk["text"]):
            continue

        value = record.get(field)

        if value is None:
            continue

        currency_supported = (
            field == "currency"
            and str(value).upper() == "INR"
            and (
                "₹" in quote
                or "inr" in quote.lower()
                or "rs." in quote.lower()
                or "rupees" in quote.lower()
            )
        )

        if not currency_supported:
            if normalize_text(str(value)) not in normalize_text(quote):
                continue

        supported_fields.add(field)

        evidence.append({
            "field": field,
            "source_id": chunk.get("source_id"),
            "source_url": chunk["source_url"],
            "page_number": chunk.get("page_number"),
            "supporting_text": quote,
            "quote_matched": True,
            "verified": False
        })

    if "full_name" not in supported_fields:
        return None

    result = {
        field: record.get(field)
        if field in supported_fields
        else None
        for field in ALLOWED_FIELDS
    }

    result["evidence"] = evidence
    result["verification_status"] = "unverified"

    return result


class ExtractionAgent:

    def __init__(self, llm):

        self.llm = llm

    def run(
        self,
        event: dict,
        sources: list[dict],
        max_calls: int = 6
    ) -> dict:

        records = []
        usage_logs = []
        warnings = []
        missing_information = []
        all_chunks = []

        for source in sources:

            all_chunks.extend(
                prepare_chunks(source, max_chunks=3)
            )

        all_chunks.sort(
            key=lambda item: item["relevance_score"],
            reverse=True
        )

        selected_chunks = all_chunks[:max_calls]

        for chunk in selected_chunks:

            try:

                result = self.llm.generate_json(
                    system_prompt=EXTRACTION_SYSTEM_PROMPT,
                    user_prompt=json.dumps({
                        "event": event,
                        "document": chunk["text"]
                    }),
                    max_tokens=2000
                )

                usage_logs.append(result["usage"])

                if result["error"]:
                    warnings.append(result["error"])
                    continue

                data = result["data"]

                for record in data.get("records") or []:

                    validated = validate_record(
                        record,
                        chunk
                    )

                    if validated:
                        records.append(validated)

                missing_information.extend(
                    str(item)
                    for item in (
                        data.get("missing_information") or []
                    )
                )

                warnings.extend(
                    str(item)
                    for item in (
                        data.get("warnings") or []
                    )
                )

            except Exception as error:

                warnings.append(
                    type(error).__name__
                )

        return {
            "agent": "extraction_agent",
            "records": records,
            "usage_logs": usage_logs,
            "missing_information": list(
                dict.fromkeys(missing_information)
            ),
            "warnings": warnings,
            "chunks_processed": len(selected_chunks)
        }
