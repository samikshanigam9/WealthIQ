from backend.services.ranking_service import (
    calculate_research_score
)

from backend.services.brief_service import (
    generate_rm_brief
)

from backend.services.identity_service import (
    normalize_name
)


class RankingAgent:

    def run(
        self,
        financial_results: list[dict],
        verification_result: dict
    ) -> dict:

        ranked_records = []

        verification_map = {
            item["record_index"]: item["verification"]
            for item in verification_result.get(
                "results", []
            )
        }

        conflicts = verification_result.get(
            "conflicts", []
        )

        for index, financial_result in enumerate(
            financial_results
        ):

            verification = verification_map.get(
                index, {}
            )

            record = financial_result.get(
                "record", {}
            )

            if "full_name" not in verification.get(
                "matched_fields", []
            ):
                continue

            name = normalize_name(
                record.get("full_name")
            )

            has_conflict = any(
                normalize_name(
                    conflict.get("documented_name")
                ) == name
                for conflict in conflicts
            )

            scoring = calculate_research_score(
                financial_result,
                verification,
                has_conflict
            )

            brief = generate_rm_brief(
                financial_result,
                verification
            )

            ranked_records.append({
                "record_index": index,
                "record": record,
                "calculation": financial_result.get(
                    "calculation", {}
                ),
                "liquidity": financial_result.get(
                    "liquidity", {}
                ),
                "verification": verification,
                "research_score": scoring["score"],
                "ranking_factors": scoring["factors"],
                "has_conflict": has_conflict,
                "rm_brief": brief,
                "requires_manual_review": True
            })

        ranked_records.sort(
            key=lambda item: item["research_score"],
            reverse=True
        )

        for rank, item in enumerate(
            ranked_records, start=1
        ):

            item["rank"] = rank

        return {
            "agent": "ranking_agent",
            "ranked_records": ranked_records,
            "total_records": len(ranked_records),
            "ranking_basis": "research_evidence_quality",
            "requires_manual_review": True
        }
