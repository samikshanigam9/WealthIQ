from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.models import Event, ResearchRun


def initialize_research(
    db: Session,
    event_id: int
):

    event = db.get(Event, event_id)

    if event is None:
        return None

    research_run = ResearchRun(
        event_id=event_id,
        status="pending",
        current_stage="event_intake",
        cache_hit=False
    )

    db.add(research_run)

    try:
        db.commit()
        db.refresh(research_run)

        return research_run

    except Exception:
        db.rollback()
        raise


def get_research_run(
    db: Session,
    run_id: int
):

    return db.get(ResearchRun, run_id)


def get_event_research_runs(
    db: Session,
    event_id: int
):

    query = (
        select(ResearchRun)
        .where(ResearchRun.event_id == event_id)
        .order_by(ResearchRun.id.desc())
    )

    return list(db.scalars(query).all())


def serialize_research_run(run):

    return {
        "run_id": run.id,
        "event_id": run.event_id,
        "status": run.status,
        "current_stage": run.current_stage,
        "cache_hit": run.cache_hit,
        "started_at": run.started_at,
        "completed_at": run.completed_at,
        "runtime_seconds": run.runtime_seconds,
        "result": run.result,
        "error_message": run.error_message
    }
