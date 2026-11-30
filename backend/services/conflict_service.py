from itertools import combinations

from backend.services.identity_service import (
    normalize_name
)

from backend.tools.financial_normalizer import (
    parse_financial_number
)


COMPARABLE_FIELDS = [
    "shares_sold",
    "price_per_share",
    "disclosed_amount",
    "currency",
    "transaction_status"
]


def detect_conflicts(
    records: list[dict]
) -> list[dict]:

    conflicts = []

    for first, second in combinations(records, 2):

        name_a = normalize_name(
            first.get("full_name")
        )

        name_b = normalize_name(
            second.get("full_name")
        )

        company_a = normalize_name(
            first.get("company_name")
        )

        company_b = normalize_name(
            second.get("company_name")
        )

        if not name_a or name_a != name_b:
            continue

        if not company_a or company_a != company_b:
            continue

        if not first.get("transaction_type"):
            continue

        if first.get("transaction_type") != second.get(
            "transaction_type"
        ):
            continue

        for field in COMPARABLE_FIELDS:

            value_a = first.get(field)
            value_b = second.get(field)

            if value_a is None or value_b is None:
                continue

            if field in {
                "shares_sold",
                "price_per_share",
                "disclosed_amount"
            }:

                number_a = parse_financial_number(value_a)
                number_b = parse_financial_number(value_b)

                if number_a is None or number_b is None:
                    continue

                different = number_a != number_b

            else:

                different = (
                    str(value_a).strip().casefold()
                    != str(value_b).strip().casefold()
                )

            if different:

                conflicts.append({
                    "flag_type": "conflicting_sources",
                    "severity": "high",
                    "field": field,
                    "documented_name": first.get("full_name"),
                    "first_value": value_a,
                    "second_value": value_b,
                    "first_evidence": first.get("evidence", []),
                    "second_evidence": second.get("evidence", []),
                    "description": (
                        "Potentially inconsistent disclosures. "
                        "Check transaction scope and document dates."
                    ),
                    "requires_manual_review": True
                })

    return conflicts
