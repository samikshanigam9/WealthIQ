from backend.services.financial_service import (
    calculate_ipo_proceeds,
    calculate_acquisition_proceeds,
    normalize_disclosed_amount,
    unknown_result
)

from backend.services.liquidity_service import (
    classify_liquidity
)


class CalculationAgent:

    def run(self, records: list[dict]) -> dict:

        results = []
        warnings = []

        for record in records:

            evidence = record.get("evidence") or []

            supported_fields = {
                item.get("field")
                for item in evidence
                if item.get("quote_matched") is True
            }

            def supported(field):

                if field in supported_fields:
                    return record.get(field)

                return None

            transaction_type = supported(
                "transaction_type"
            )

            shares = supported("shares_sold")
            price = supported("price_per_share")
            currency = supported("currency")

            disclosed_amount = supported(
                "disclosed_amount"
            )

            if disclosed_amount is not None:

                calculation = normalize_disclosed_amount(
                    disclosed_amount,
                    currency
                )

            elif transaction_type == "ipo_ofs":

                calculation = calculate_ipo_proceeds(
                    shares,
                    price,
                    currency=currency
                )

            elif transaction_type == "acquisition":

                calculation = calculate_acquisition_proceeds(
                    shares,
                    price,
                    currency=currency
                )

            elif transaction_type == "buyback":

                calculation = unknown_result(
                    "Confirmed accepted share quantity "
                    "is required for buyback calculation"
                )

            else:

                calculation = unknown_result(
                    "Insufficient supported transaction inputs"
                )

            liquidity = classify_liquidity(
                supported("transaction_status")
            )

            result = {
                "record": record,
                "calculation": calculation,
                "liquidity": liquidity,
                "verification_status": "unverified"
            }

            if calculation["amount_status"] == "unknown":

                warnings.append(
                    "Some transaction amounts remain unknown"
                )

            results.append(result)

        return {
            "agent": "calculation_agent",
            "results": results,
            "records_processed": len(results),
            "warnings": list(dict.fromkeys(warnings))
        }
