def generate_rm_brief(
    financial_result: dict,
    verification: dict
) -> dict:

    record = financial_result.get(
        "record", {}
    )

    calculation = financial_result.get(
        "calculation", {}
    )

    liquidity = financial_result.get(
        "liquidity", {}
    )

    matched_fields = set(
        verification.get("matched_fields", [])
    )

    name = (
        record.get("full_name")
        if "full_name" in matched_fields
        else "Unverified participant"
    )

    company = (
        record.get("company_name")
        if "company_name" in matched_fields
        else "Company association unconfirmed"
    )

    role = (
        record.get("role")
        if "role" in matched_fields
        else None
    )

    amount = calculation.get(
        "amount_display", "Unknown"
    )

    liquidity_status = liquidity.get(
        "liquidity_status", "unknown"
    )

    identity_line = f"{name} — {company}"

    if role:
        identity_line += f" ({role})"

    transaction_line = (
        "Candidate gross transaction amount: "
        f"{amount}. Not verified as cash received."
    )

    timing_line = (
        f"Candidate liquidity status: "
        f"{liquidity_status}."
    )

    action_line = (
        "Review official transaction disclosures "
        "and confirm attribution and payment status."
    )

    evidence_urls = []

    for item in verification.get("evidence", []):

        if (
            item.get("quote_verified")
            and item.get("value_matched")
            and item.get("source_url")
        ):

            evidence_urls.append(
                item["source_url"]
            )

    return {
        "summary": "\n".join([
            identity_line,
            transaction_line,
            timing_line,
            action_line
        ]),
        "identity_summary": identity_line,
        "transaction_summary": transaction_line,
        "timing_summary": timing_line,
        "recommended_review": action_line,
        "source_urls": list(
            dict.fromkeys(evidence_urls)
        ),
        "verification_status": verification.get(
            "status", "unverified"
        ),
        "requires_manual_review": True
    }
