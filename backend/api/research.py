from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db

from backend.services.event_service import get_event

from backend.services.research_service import (
    initialize_research,
    get_research_run,
    get_event_research_runs,
    serialize_research_run
)


router = APIRouter(
    prefix="/api/v1/research",
    tags=["Research Workflow"]
)


@router.post(
    "/events/{event_id}/start",
    status_code=201
)
def start_research(
    event_id: int,
    db: Session = Depends(get_db)
):

    run = initialize_research(db, event_id)

    if run is None:
        raise HTTPException(
            status_code=404,
            detail="Financial event not found"
        )

    return {
        "message": "Research run initialized",
        "run": serialize_research_run(run)
    }


@router.get("/runs/{run_id}")
def retrieve_research_run(
    run_id: int,
    db: Session = Depends(get_db)
):

    run = get_research_run(db, run_id)

    if run is None:
        raise HTTPException(
            status_code=404,
            detail="Research run not found"
        )

    return serialize_research_run(run)


@router.get("/events/{event_id}/runs")
def retrieve_event_runs(
    event_id: int,
    db: Session = Depends(get_db)
):

    if get_event(db, event_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Financial event not found"
        )

    runs = get_event_research_runs(db, event_id)

    return [
        serialize_research_run(run)
        for run in runs
    ]


@router.post("/runs/{run_id}/execute")
def execute_research_run(
    run_id: int,
    db: Session = Depends(get_db)
):

    run = get_research_run(db, run_id)

    if run is None:

        raise HTTPException(
            status_code=404,
            detail="Research run not found"
        )

    if run.status != "pending":

        raise HTTPException(
            status_code=409,
            detail="Research run is not pending"
        )

    from backend.config import settings

    if not settings.LIVE_RESEARCH_ENABLED:
        raise HTTPException(
            status_code=503,
            detail=(
                "Live execution is disabled until "
                "API budget enforcement is implemented"
            )
        )

    from backend.orchestration.live_execution import execute_live

    try:
        return execute_live(db, run_id)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))


@router.get("/runs/{run_id}/results")
def retrieve_ranked_results(
    run_id: int,
    db: Session = Depends(get_db)
):

    run = get_research_run(db, run_id)

    if run is None:

        raise HTTPException(
            status_code=404,
            detail="Research run not found"
        )

    result = run.result or {}

    ranking = result.get("ranking", {})

    return {
        "run_id": run.id,
        "event_id": run.event_id,
        "status": run.status,
        "current_stage": run.current_stage,
        "ranked_records": ranking.get(
            "ranked_records", []
        ),
        "total_records": ranking.get(
            "total_records", 0
        ),
        "ranking_basis": "research_evidence_quality",
        "requires_manual_review": True,
        "warnings": result.get("warnings", []),
        "error_message": run.error_message
    }


from fastapi.responses import Response

from backend.services.cost_report_service import (
    get_run_cost_summary,
    generate_cost_csv
)


@router.get("/runs/{run_id}/cost")
def retrieve_run_cost(
    run_id: int,
    db: Session = Depends(get_db)
):

    result = get_run_cost_summary(db, run_id)

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Research run not found"
        )

    return result


@router.get("/runs/{run_id}/cost/csv")
def download_run_cost(
    run_id: int,
    db: Session = Depends(get_db)
):

    csv_data = generate_cost_csv(db, run_id)

    if csv_data is None:

        raise HTTPException(
            status_code=404,
            detail="Research run not found"
        )

    return Response(
        content=csv_data,
        media_type="text/csv",
        headers={
            "Content-Disposition": (
                f"attachment; filename=run_{run_id}_cost.csv"
            )
        }
    )
