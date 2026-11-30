from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.schemas.event import EventInput, EventOutput
from backend.schemas.source import SourceOutput

from backend.services.event_service import (
    create_event,
    get_event,
    list_events,
    get_event_sources
)


router = APIRouter(
    prefix="/api/v1/events",
    tags=["Financial Events"]
)


@router.post(
    "",
    response_model=EventOutput,
    status_code=201
)
def create_financial_event(
    payload: EventInput,
    db: Session = Depends(get_db)
):

    return create_event(db, payload)


@router.get(
    "",
    response_model=list[EventOutput]
)
def retrieve_events(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):

    return list_events(db, skip, limit)


@router.get(
    "/{event_id}",
    response_model=EventOutput
)
def retrieve_event(
    event_id: int,
    db: Session = Depends(get_db)
):

    event = get_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Financial event not found"
        )

    return event


@router.get(
    "/{event_id}/sources",
    response_model=list[SourceOutput]
)
def retrieve_event_sources(
    event_id: int,
    db: Session = Depends(get_db)
):

    event = get_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Financial event not found"
        )

    return get_event_sources(db, event_id)
