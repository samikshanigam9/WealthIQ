import csv
import io

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.models import CostLog, ResearchRun
from backend.services.cost_service import summarize_costs


def get_run_cost_summary(
    db: Session,
    run_id: int
):

    run = db.get(ResearchRun, run_id)

    if run is None:
        return None

    logs = list(
        db.scalars(
            select(CostLog).where(
                CostLog.run_id == run_id
            )
        ).all()
    )

    total_cost = (
        summarize_costs(
            [log.cost_usd for log in logs]
        )
        if logs or run.cache_hit
        else None
    )

    return {
        "run_id": run.id,
        "event_id": run.event_id,
        "status": run.status,
        "total_input_tokens": (
            sum(log.input_tokens for log in logs)
            if all(log.input_tokens is not None for log in logs)
            else None
        ),
        "total_output_tokens": (
            sum(log.output_tokens for log in logs)
            if all(log.output_tokens is not None for log in logs)
            else None
        ),
        "logged_cost_usd": (
            str(total_cost)
            if total_cost is not None
            else None
        ),
        "runtime_seconds": (
            str(run.runtime_seconds)
            if run.runtime_seconds is not None
            else None
        ),
        "cache_hit": run.cache_hit,
        "operation_count": len(logs),
        "cost_scope": "Logged operations only"
    }


def generate_cost_csv(
    db: Session,
    run_id: int
):

    run = db.get(ResearchRun, run_id)

    if run is None:
        return None

    logs = db.scalars(
        select(CostLog).where(
            CostLog.run_id == run_id
        ).order_by(CostLog.id)
    ).all()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "run_id",
        "event_id",
        "agent_name",
        "model_name",
        "input_tokens",
        "output_tokens",
        "cost_usd",
        "runtime_seconds",
        "cache_hit"
    ])

    for log in logs:

        writer.writerow([
            log.run_id,
            run.event_id,
            log.agent_name,
            log.model_name,
            log.input_tokens,
            log.output_tokens,
            log.cost_usd,
            log.runtime_seconds,
            log.cache_hit
        ])

    return output.getvalue()
