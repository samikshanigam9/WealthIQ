from decimal import Decimal

import pytest

from backend.services.cost_service import (
    calculate_token_cost,
    summarize_costs
)

from backend.services.budget_service import (
    EventBudget,
    BudgetExceededError,
    UnknownPricingError
)

from backend.services.cache_service import (
    build_cache_key
)


def test_token_cost():

    result = calculate_token_cost(
        1000000,
        1000000,
        1,
        4
    )

    assert result == Decimal("5")


def test_zero_token_cost():

    result = calculate_token_cost(
        0, 0, 1, 4
    )

    assert result == Decimal("0")


def test_unknown_pricing():

    assert calculate_token_cost(
        100, 100, -1, 4
    ) is None


def test_missing_token_usage():

    assert calculate_token_cost(
        None, 100, 1, 4
    ) is None


def test_total_cost():

    result = summarize_costs([
        Decimal("0.20"),
        Decimal("0.30")
    ])

    assert result == Decimal("0.50")


def test_unknown_total_cost():

    assert summarize_costs([
        Decimal("0.20"),
        None
    ]) is None


def test_default_budget():

    budget = EventBudget(2)

    assert budget.remaining == Decimal("2")


def test_budget_reservation():

    budget = EventBudget(2)

    budget.reserve("0.5")

    assert budget.remaining == Decimal("1.5")


def test_budget_exceeded():

    budget = EventBudget(2)

    with pytest.raises(BudgetExceededError):

        budget.reserve("3")


def test_budget_exact_limit():

    budget = EventBudget(2)

    with pytest.raises(BudgetExceededError):

        budget.reserve("2")


def test_budget_unknown_cost():

    budget = EventBudget(2)

    with pytest.raises(UnknownPricingError):

        budget.reserve(None)


def test_budget_settlement():

    budget = EventBudget(2)

    reservation = budget.reserve("0.5")

    budget.settle(reservation, "0.3")

    assert budget.spent == Decimal("0.3")
    assert budget.remaining == Decimal("1.7")


def test_deterministic_cache_key():

    first = {
        "company_name": "Example Company",
        "event_type": "ipo"
    }

    second = {
        "event_type": "ipo",
        "company_name": "Example Company"
    }

    assert build_cache_key(first) == build_cache_key(second)


def test_different_event_cache_key():

    first = {
        "company_name": "Company A",
        "event_type": "ipo"
    }

    second = {
        "company_name": "Company B",
        "event_type": "ipo"
    }

    assert build_cache_key(first) != build_cache_key(second)


def test_cache_key_length():

    assert len(build_cache_key({"event": "test"})) == 64
