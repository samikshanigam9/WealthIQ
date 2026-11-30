from decimal import Decimal, ROUND_HALF_UP

from backend.tools.financial_normalizer import (
    parse_financial_number,
    format_inr
)


MONEY_PRECISION = Decimal("0.01")


def round_money(value: Decimal) -> Decimal:

    return value.quantize(
        MONEY_PRECISION,
        rounding=ROUND_HALF_UP
    )


def unknown_result(reason: str) -> dict:

    return {
        "amount_min": None,
        "amount_max": None,
        "currency": None,
        "amount_status": "unknown",
        "calculation_details": reason,
        "amount_display": "Unknown",
        "verification_status": "unverified"
    }


def calculate_share_proceeds(
    shares,
    price_min,
    price_max=None,
    currency=None
) -> dict:

    if str(currency or "").upper() != "INR":

        return unknown_result(
            "INR currency is not established"
        )

    quantity = parse_financial_number(shares)
    minimum_price = parse_financial_number(price_min)

    maximum_price = (
        parse_financial_number(price_max)
        if price_max is not None
        else minimum_price
    )

    if any(
        value is None
        for value in [
            quantity,
            minimum_price,
            maximum_price
        ]
    ):

        return unknown_result(
            "Required financial inputs are missing"
        )

    if minimum_price > maximum_price:

        return unknown_result(
            "Invalid price range"
        )

    if quantity != quantity.to_integral_value():

        return unknown_result(
            "Share quantity must be an integer"
        )

    amount_min = round_money(
        quantity * minimum_price
    )

    amount_max = round_money(
        quantity * maximum_price
    )

    display = format_inr(amount_min)

    if amount_min != amount_max:

        display += " - " + format_inr(amount_max)

    return {
        "amount_min": str(amount_min),
        "amount_max": str(amount_max),
        "currency": "INR",
        "amount_status": "calculated",
        "calculation_details": (
            f"{quantity} shares multiplied by "
            f"INR {minimum_price} to {maximum_price}"
        ),
        "amount_display": display,
        "verification_status": "unverified"
    }


def calculate_ipo_proceeds(
    shares_sold,
    offer_price,
    upper_price=None,
    currency=None
) -> dict:

    return calculate_share_proceeds(
        shares_sold,
        offer_price,
        upper_price,
        currency
    )


def calculate_acquisition_proceeds(
    shares_transferred,
    price_per_share,
    currency=None
) -> dict:

    return calculate_share_proceeds(
        shares_transferred,
        price_per_share,
        currency=currency
    )


def calculate_buyback_proceeds(
    shares_accepted,
    buyback_price,
    currency=None
) -> dict:

    return calculate_share_proceeds(
        shares_accepted,
        buyback_price,
        currency=currency
    )


def normalize_disclosed_amount(
    amount,
    currency=None
) -> dict:

    if str(currency or "").upper() != "INR":

        return unknown_result(
            "INR currency is not established"
        )

    normalized = parse_financial_number(amount)

    if normalized is None:

        return unknown_result(
            "Disclosed amount could not be normalized"
        )

    normalized = round_money(normalized)

    return {
        "amount_min": str(normalized),
        "amount_max": str(normalized),
        "currency": "INR",
        "amount_status": "disclosed",
        "calculation_details": (
            f"Normalized disclosed amount: {amount}"
        ),
        "amount_display": format_inr(normalized),
        "verification_status": "unverified"
    }
