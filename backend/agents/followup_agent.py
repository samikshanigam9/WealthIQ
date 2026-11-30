import json

from backend.prompts.financial_extraction import (
    FOLLOW_UP_SYSTEM_PROMPT
)


ALLOWED_GAPS = {
    "final offer price",
    "selling shareholders",
    "transaction consideration",
    "transaction completion",
    "shares sold",
    "settlement date",
    "official prospectus"
}


class FollowUpAgent:

    def __init__(self, llm):

        self.llm = llm

    def run(
        self,
        event: dict,
        missing_information: list[str]
    ) -> dict:

        gaps = [
            gap for gap in ALLOWED_GAPS
            if any(
                gap in item.lower()
                for item in missing_information
            )
        ]

        if not gaps:

            return {
                "queries": [],
                "usage": None,
                "error": None
            }

        result = self.llm.generate_json(
            system_prompt=FOLLOW_UP_SYSTEM_PROMPT,
            user_prompt=json.dumps({
                "company_name": event["company_name"],
                "event_name": event["event_name"],
                "event_type": event["event_type"],
                "missing_information": sorted(gaps)
            }),
            max_tokens=500
        )

        if result["error"]:

            return {
                "queries": [],
                "usage": result["usage"],
                "error": result["error"]
            }

        queries = []

        for gap in sorted(gaps)[:2]:

            queries.append(
                f'{event["company_name"]} '
                f'{event["event_name"]} '
                f'{gap} official filing'
            )

        return {
            "queries": queries,
            "usage": result["usage"],
            "error": None
        }
