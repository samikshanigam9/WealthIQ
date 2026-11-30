from itertools import combinations

from backend.services.identity_service import (
    compare_identity
)

from backend.services.verification_service import (
    verify_record
)

from backend.services.conflict_service import (
    detect_conflicts
)


class VerificationAgent:

    def run(
        self,
        records: list[dict],
        sources: list[dict]
    ) -> dict:

        results = []
        flags = []
        identity_matches = []

        for index, record in enumerate(records):

            verification = verify_record(
                record,
                sources
            )

            results.append({
                "record_index": index,
                "record": record,
                "verification": verification
            })

            if verification["missing_fields"]:

                flags.append({
                    "flag_type": "missing_evidence",
                    "severity": "high",
                    "record_index": index,
                    "description": (
                        "Some fields lack matching evidence"
                    ),
                    "fields": verification["missing_fields"]
                })

        for first, second in combinations(
            enumerate(records), 2
        ):

            first_index, first_record = first
            second_index, second_record = second

            match = compare_identity(
                first_record,
                second_record
            )

            if (
                match["confidence"] is not None
                and match["confidence"] >= 0.50
            ):

                identity_matches.append({
                    "first_record_index": first_index,
                    "second_record_index": second_index,
                    **match
                })

        conflicts = detect_conflicts(records)

        flags.extend(conflicts)

        return {
            "agent": "verification_agent",
            "records_checked": len(records),
            "results": results,
            "identity_matches": identity_matches,
            "conflicts": conflicts,
            "flags": flags,
            "requires_manual_review": True,
            "status": (
                "partially_verified"
                if any(
                    item["verification"]["matched_fields"]
                    for item in results
                )
                else "unverified"
            )
        }
