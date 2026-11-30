import time
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from backend.database.models import (
    Event,
    ResearchRun,
    CostLog
)
from backend.agents.research_agent import ResearchAgent
from backend.agents.extraction_agent import ExtractionAgent
from backend.agents.followup_agent import FollowUpAgent
from backend.tools.llm_client import LLMClient
from backend.services.cost_service import calculate_llm_cost
from backend.agents.calculation_agent import CalculationAgent
from backend.agents.verification_agent import VerificationAgent
from backend.agents.ranking_agent import RankingAgent



def utc_now():

    return datetime.now(timezone.utc).replace(tzinfo=None)


class ResearchWorkflow:

    def __init__(self, db: Session):

        self.db = db

    def update_stage(
        self,
        run,
        stage: str
    ):

        run.current_stage = stage
        self.db.commit()

    def log_usage(
        self,
        run_id: int,
        agent_name: str,
        usage: dict
    ):

        self.db.add(
            CostLog(
                run_id=run_id,
                agent_name=agent_name,
                model_name=usage.get("model"),
                input_tokens=usage.get("input_tokens"),
                output_tokens=usage.get("output_tokens"),
                runtime_seconds=usage.get(
                    "runtime_seconds"
                ),
                cost_usd=calculate_llm_cost(
                    usage.get("input_tokens"),
                    usage.get("output_tokens")
                )
            )
        )

        self.db.commit()

    def execute(
        self,
        run_id: int
    ) -> dict:

        start_time = time.perf_counter()

        run = self.db.get(
            ResearchRun, run_id
        )

        if run is None:
            raise ValueError("Research run not found")

        if run.status != "pending":
            raise ValueError("Run is not pending")

        event = self.db.get(
            Event, run.event_id
        )

        if event is None:
            raise ValueError("Financial event not found")

        event_data = {
            "event_id": event.id,
            "company_name": event.company_name,
            "event_name": event.event_name,
            "event_type": event.event_type
        }

        run.status = "running"
        self.db.commit()

        try:

            self.update_stage(
                run, "source_discovery"
            )

            research = ResearchAgent(self.db).run(
                event
            )

            if not research["sources"]:

                run.status = "failed"
                run.error_message = (
                    "No usable public documents found"
                )

                run.result = {
                    "event": event_data,
                    "warnings": research["warnings"],
                    "records": []
                }

            else:

                self.update_stage(
                    run, "data_extraction"
                )

                llm = LLMClient()

                extraction = ExtractionAgent(llm).run(
                    event_data,
                    research["sources"],
                    max_calls=6
                )

                for usage in extraction["usage_logs"]:

                    self.log_usage(
                        run.id,
                        "extraction_agent",
                        usage
                    )

                self.update_stage(
                    run, "follow_up"
                )

                followup = FollowUpAgent(llm).run(
                    event_data,
                    extraction["missing_information"]
                )

                if followup["usage"]:

                    self.log_usage(
                        run.id,
                        "followup_agent",
                        followup["usage"]
                    )

                self.update_stage(
                    run, "financial_calculation"
                )

                calculation = CalculationAgent().run(
                    extraction["records"]
                )

                self.update_stage(
                    run, "verification"
                )

                verification = VerificationAgent().run(
                    extraction["records"],
                    research["sources"]
                )

                self.update_stage(
                    run, "ranking"
                )

                ranking = RankingAgent().run(
                    calculation["results"],
                    verification
                )

                source_summary = [
                    {
                        "source_id": source["source_id"],
                        "title": source["title"],
                        "url": source["url"],
                        "source_type": source["source_type"]
                    }
                    for source in research["sources"]
                ]

                run.result = {
                    "event": event_data,
                    "sources": source_summary,
                    "records": extraction["records"],
                    "verification": verification,
                    "ranking": ranking,
                    "financial_results": calculation["results"],
                    "calculation_warnings": calculation["warnings"],
                    "missing_information": (
                        extraction["missing_information"]
                    ),
                    "follow_up_queries": followup["queries"],
                    "warnings": (
                        research["warnings"]
                        + extraction["warnings"]
                        + (
                            [followup["error"]]
                            if followup["error"]
                            else []
                        )
                    ),
                    "verification_status": "unverified",
                    "budget_enforced": False
                }

                run.status = (
                    "partial"
                    if extraction["records"]
                    else "failed"
                )

                run.current_stage = (
                    "awaiting_manual_review"
                )

                if not extraction["records"]:

                    run.error_message = (
                        "No supported candidate records extracted"
                    )

        except Exception as error:

            self.db.rollback()

            run = self.db.get(
                ResearchRun, run_id
            )

            run.status = "failed"
            run.error_message = type(error).__name__

        finally:

            run.completed_at = utc_now()

            run.runtime_seconds = round(
                time.perf_counter() - start_time, 3
            )

            self.db.commit()

        return {
            "run_id": run.id,
            "event_id": run.event_id,
            "status": run.status,
            "current_stage": run.current_stage,
            "result": run.result,
            "error_message": run.error_message
        }
