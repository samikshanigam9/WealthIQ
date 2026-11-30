def calculate_evidence_score(
    verification: dict
) -> float:

    matched = len(
        verification.get("matched_fields", [])
    )

    missing = len(
        verification.get("missing_fields", [])
    )

    total = matched + missing

    if total == 0:
        return 0.0

    return round(
        (matched / total) * 100,
        2
    )


def calculate_research_score(
    financial_result: dict,
    verification: dict,
    has_conflict: bool = False
) -> dict:

    calculation = financial_result.get(
        "calculation", {}
    )

    record = financial_result.get(
        "record", {}
    )

    liquidity = financial_result.get(
        "liquidity", {}
    )

    matched_fields = set(
        verification.get("matched_fields", [])
    )

    factors = []

    evidence_score = calculate_evidence_score(
        verification
    )

    score = evidence_score * 0.50

    factors.append(
        f"Evidence completeness: {evidence_score}%"
    )

    if "full_name" in matched_fields:

        score += 15

        factors.append(
            "Documented participant name"
        )

    if "company_name" in matched_fields:

        score += 10

        factors.append(
            "Documented company association"
        )

    if "role" in matched_fields:

        score += 5

        factors.append(
            "Documented professional role"
        )

    if calculation.get("amount_status") in {
        "disclosed",
        "calculated"
    }:

        score += 10

        factors.append(
            "Candidate amount available for review"
        )

    if liquidity.get("liquidity_status") not in {
        None,
        "unknown"
    }:

        score += 10

        factors.append(
            "Candidate transaction timing available"
        )

    if has_conflict:

        score -= 30

        factors.append(
            "Conflicting disclosures require review"
        )

    score = round(
        max(0, min(score, 100)),
        2
    )

    return {
        "score": score,
        "factors": factors,
        "evidence_score": evidence_score,
        "requires_manual_review": True
    }
