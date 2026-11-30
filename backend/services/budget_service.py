from decimal import Decimal

from backend.config import settings


class BudgetExceededError(RuntimeError):
    pass


class UnknownPricingError(RuntimeError):
    pass


class EventBudget:

    def __init__(self, limit=None):

        self.limit = Decimal(str(
            settings.MAX_EVENT_COST_USD
            if limit is None
            else limit
        ))

        if not self.limit.is_finite() or self.limit <= 0:
            raise ValueError("Invalid event budget")

        self.spent = Decimal("0")
        self.reserved = Decimal("0")

    @property
    def remaining(self):

        return self.limit - self.spent - self.reserved

    def reserve(self, projected_cost):

        if projected_cost is None:

            raise UnknownPricingError(
                "Operation pricing is unknown"
            )

        cost = Decimal(str(projected_cost))

        if not cost.is_finite() or cost < 0:
            raise ValueError("Invalid projected cost")

        if cost >= self.remaining:

            raise BudgetExceededError(
                "Operation would reach or exceed event budget"
            )

        self.reserved += cost

        return cost

    def settle(self, reservation, actual_cost):

        reservation = Decimal(str(reservation))

        if reservation < 0 or reservation > self.reserved:
            raise ValueError("Invalid reservation")

        if actual_cost is None:

            self.reserved -= reservation
            self.spent += reservation

            raise UnknownPricingError(
                "Actual operation expenditure unavailable"
            )

        actual = Decimal(str(actual_cost))

        if not actual.is_finite() or actual < 0:
            raise ValueError("Invalid actual expenditure")

        self.reserved -= reservation
        self.spent += actual

        if self.spent >= self.limit:

            raise BudgetExceededError(
                "Event budget reached or exceeded"
            )

    def summary(self):

        return {
            "budget_usd": str(self.limit),
            "spent_usd": str(self.spent),
            "reserved_usd": str(self.reserved),
            "remaining_usd": str(self.remaining),
            "within_budget": self.spent < self.limit
        }
