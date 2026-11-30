from contextvars import ContextVar
from backend.config import settings
from backend.services.budget_service import EventBudget

active_guard = ContextVar("active_guard", default=None)


class LiveGuard:

    def __init__(self):
        rates = (
            settings.LLM_INPUT_COST_PER_MILLION,
            settings.LLM_OUTPUT_COST_PER_MILLION,
            settings.SEARCH_COST_PER_REQUEST
        )

        if any(rate != 0 for rate in rates):
            raise RuntimeError(
                "This implementation requires confirmed free-tier pricing."
            )

        self.budget = EventBudget()
        self.search_calls = 0
        self.llm_calls = 0

    def authorize(self, operation):

        if operation == "search":
            if self.search_calls >= 4:
                raise RuntimeError("Search call limit reached")

            self.search_calls += 1

        elif operation == "llm":
            if self.llm_calls >= 7:
                raise RuntimeError("LLM call limit reached")

            self.llm_calls += 1

        else:
            raise ValueError("Unknown operation")

        reservation = self.budget.reserve(0)
        self.budget.settle(reservation, 0)

    def summary(self):
        return {
            **self.budget.summary(),
            "search_calls": self.search_calls,
            "llm_calls": self.llm_calls,
            "pricing_mode": "confirmed_free_tier"
        }


def authorize_operation(operation):
    guard = active_guard.get()

    if guard is not None:
        guard.authorize(operation)
    elif settings.LIVE_RESEARCH_ENABLED:
        raise RuntimeError("Live execution guard missing")
