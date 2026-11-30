from backend.agents.extraction_agent import (
    normalize_text,
    validate_quote
)


def verify_evidence(
    record: dict,
    evidence: dict,
    sources: list[dict]
) -> dict:

    field = evidence.get("field")
    quote = evidence.get("supporting_text", "")
    value = record.get(field)

    result = {
        **evidence,
        "quote_verified": False,
        "value_matched": False,
        "verified": False,
        "requires_manual_review": True
    }

    source = next(
        (
            item for item in sources
            if item.get("source_id")
            == evidence.get("source_id")
            and item.get("url")
            == evidence.get("source_url")
        ),
        None
    )

    if source is None:

        result["reason"] = "Source not found"
        return result

    page_number = evidence.get("page_number")

    if page_number is not None:

        page = next(
            (
                item for item in source.get("pages", [])
                if item.get("page_number") == page_number
            ),
            None
        )

        if page is None:

            result["reason"] = "Referenced page not found"
            return result

        document_text = page.get("text", "")

    else:

        document_text = source.get("full_text", "")

    if not validate_quote(quote, document_text):

        result["reason"] = "Quote not found in source"
        return result

    result["quote_verified"] = True

    if value is None:

        result["reason"] = "Claim value is missing"
        return result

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

    if not currency_supported and normalize_text(str(value)) not in normalize_text(quote):

        result["reason"] = "Claim value not found in quote"
        return result

    result["value_matched"] = True

    result["reason"] = (
        "Text matched; semantic attribution "
        "requires additional verification"
    )

    return result


def verify_record(
    record: dict,
    sources: list[dict]
) -> dict:

    checked_evidence = [
        verify_evidence(record, item, sources)
        for item in record.get("evidence", [])
    ]

    matched_fields = {
        item.get("field")
        for item in checked_evidence
        if item["quote_verified"]
        and item["value_matched"]
    }

    required_fields = {
        field
        for field, value in record.items()
        if value is not None
        and field not in {
            "evidence",
            "verification_status"
        }
    }

    missing_fields = required_fields - matched_fields

    if not matched_fields:
        status = "unverified"

    else:
        status = "partially_verified"

    return {
        "status": status,
        "evidence": checked_evidence,
        "matched_fields": sorted(matched_fields),
        "missing_fields": sorted(missing_fields),
        "requires_manual_review": True
    }
