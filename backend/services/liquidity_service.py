def classify_liquidity(
    transaction_status: str | None
) -> dict:

    status = (
        transaction_status or ""
    ).strip().lower()

    mapping = {
        "proposed": "expected",
        "announced": "expected",
        "expected": "expected",
        "pending": "conditional",
        "conditional": "conditional",
        "subject to approval": "conditional",
        "payment confirmed": "realized",
        "payment received": "realized",
        "unrealized": "unrealized"
    }

    liquidity_status = mapping.get(
        status, "unknown"
    )

    return {
        "liquidity_status": liquidity_status,
        "timing_details": (
            transaction_status
            or "Transaction timing not established"
        ),
        "verification_status": "unverified"
    }
