import re

from decimal import Decimal, InvalidOperation


UNIT_MULTIPLIERS = {
    "": Decimal("1"),
    "thousand": Decimal("1000"),
    "lakh": Decimal("100000"),
    "lakhs": Decimal("100000"),
    "lac": Decimal("100000"),
    "lacs": Decimal("100000"),
    "crore": Decimal("10000000"),
    "crores": Decimal("10000000"),
    "cr": Decimal("10000000"),
    "million": Decimal("1000000"),
    "billion": Decimal("1000000000")
}


def parse_financial_number(value) -> Decimal | None:

    if value is None or isinstance(value, bool):
        return None

    if isinstance(value, (int, float, Decimal)):

        try:
            number = Decimal(str(value))

            if not number.is_finite() or number < 0:
                return None

            return number

        except InvalidOperation:
            return None

    text = str(value).strip().lower()

    if not text:
        return None

    text = re.sub(
        r"^(?:inr|rs\.?|₹)\s*",
        "",
        text
    )

    text = text.replace(",", "").strip()

    match = re.fullmatch(
        r"(\d+(?:\.\d+)?)\s*([a-z]*)\.?",
        text
    )

    if not match:
        return None

    number_text, unit = match.groups()

    if unit not in UNIT_MULTIPLIERS:
        return None

    try:

        number = (
            Decimal(number_text)
            * UNIT_MULTIPLIERS[unit]
        )

        if not number.is_finite() or number < 0:
            return None

        return number

    except InvalidOperation:
        return None


def format_inr(amount: Decimal | None) -> str:

    if amount is None:
        return "Unknown"

    if amount >= Decimal("10000000"):

        value = amount / Decimal("10000000")

        return f"INR {value:.2f} crore"

    if amount >= Decimal("100000"):

        value = amount / Decimal("100000")

        return f"INR {value:.2f} lakh"

    return f"INR {amount:,.2f}"
