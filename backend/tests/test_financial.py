from decimal import Decimal

from backend.tools.financial_normalizer import (
    parse_financial_number
)

from backend.services.financial_service import (
    calculate_ipo_proceeds,
    calculate_acquisition_proceeds,
    calculate_buyback_proceeds,
    normalize_disclosed_amount
)

from backend.services.liquidity_service import (
    classify_liquidity
)

from backend.agents.calculation_agent import (
    CalculationAgent
)


def test_lakh():

    assert parse_financial_number("1 lakh") == Decimal(
        "100000"
    )


def test_crore():

    assert parse_financial_number("2.5 crore") == Decimal(
        "25000000"
    )


def test_indian_number_format():

    assert parse_financial_number("1,00,000") == Decimal(
        "100000"
    )


def test_million():

    assert parse_financial_number("1 million") == Decimal(
        "1000000"
    )


def test_invalid_number():

    assert parse_financial_number("unknown") is None


def test_negative_number():

    assert parse_financial_number("-100") is None


def test_ipo_proceeds():

    result = calculate_ipo_proceeds(
        500000,
        200,
        currency="INR"
    )

    assert result["amount_min"] == "100000000.00"


def test_ipo_price_range():

    result = calculate_ipo_proceeds(
        500000,
        180,
        200,
        currency="INR"
    )

    assert result["amount_min"] == "90000000.00"
    assert result["amount_max"] == "100000000.00"


def test_acquisition_proceeds():

    result = calculate_acquisition_proceeds(
        10000,
        500,
        currency="INR"
    )

    assert result["amount_min"] == "5000000.00"


def test_buyback_proceeds():

    result = calculate_buyback_proceeds(
        1000,
        250,
        currency="INR"
    )

    assert result["amount_min"] == "250000.00"


def test_missing_input():

    result = calculate_ipo_proceeds(
        None,
        200,
        currency="INR"
    )

    assert result["amount_status"] == "unknown"


def test_invalid_price_range():

    result = calculate_ipo_proceeds(
        1000,
        200,
        100,
        currency="INR"
    )

    assert result["amount_min"] is None


def test_disclosed_amount():

    result = normalize_disclosed_amount(
        "2 crore",
        "INR"
    )

    assert result["amount_min"] == "20000000.00"


def test_unconfirmed_currency():

    result = calculate_ipo_proceeds(
        1000,
        200
    )

    assert result["amount_min"] is None


def test_foreign_currency():

    result = normalize_disclosed_amount(
        "100000",
        "USD"
    )

    assert result["amount_status"] == "unknown"


def test_fractional_shares():

    result = calculate_ipo_proceeds(
        "10.5",
        "200",
        currency="INR"
    )

    assert result["amount_min"] is None


def test_announced_liquidity():

    result = classify_liquidity("announced")

    assert result["liquidity_status"] == "expected"


def test_completed_not_automatically_realized():

    result = classify_liquidity("completed")

    assert result["liquidity_status"] == "unknown"


def test_confirmed_payment():

    result = classify_liquidity(
        "payment confirmed"
    )

    assert result["liquidity_status"] == "realized"


def test_agent_rejects_unsupported_amount():

    agent = CalculationAgent()

    result = agent.run([
        {
            "full_name": "Synthetic Person",
            "disclosed_amount": "10 crore",
            "currency": "INR",
            "evidence": []
        }
    ])

    calculation = result["results"][0]["calculation"]

    assert calculation["amount_status"] == "unknown"
