from decimal import Decimal

from backend.config import settings


MILLION = Decimal("1000000")


def calculate_token_cost(
    input_tokens,
    output_tokens,
    input_rate,
    output_rate
):

    if input_tokens is None or output_tokens is None:
        return None

    values = [
        Decimal(str(input_tokens)),
        Decimal(str(output_tokens)),
        Decimal(str(input_rate)),
        Decimal(str(output_rate))
    ]

    if any(
        not value.is_finite() or value < 0
        for value in values
    ):
        return None

    input_count, output_count, in_rate, out_rate = values

    return (
        input_count * in_rate / MILLION
        + output_count * out_rate / MILLION
    )


def calculate_llm_cost(
    input_tokens,
    output_tokens
):

    return calculate_token_cost(
        input_tokens,
        output_tokens,
        settings.LLM_INPUT_COST_PER_MILLION,
        settings.LLM_OUTPUT_COST_PER_MILLION
    )


def calculate_search_cost(search_calls):

    rate = Decimal(
        str(settings.SEARCH_COST_PER_REQUEST)
    )

    if not rate.is_finite() or rate < 0:
        return None

    if search_calls < 0:
        return None

    return Decimal(str(search_calls)) * rate


def summarize_costs(costs):

    if any(cost is None for cost in costs):
        return None

    return sum(
        (Decimal(str(cost)) for cost in costs),
        Decimal("0")
    )
