from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.models import Event, Source
from backend.schemas.event import EventInput


def create_event(db: Session, payload: EventInput):

    event = Event(
        company_name=payload.company_name.strip(),
        event_name=payload.event_name.strip(),
        event_type=payload.event_type.value,
        event_date=payload.event_date,
        description=payload.description,
        status="unknown"
    )

    db.add(event)

    try:
        db.flush()

        if payload.source_url:
            source = Source(
                event_id=event.id,
                title="User-provided source",
                url=str(payload.source_url),
                source_type="other"
            )

            db.add(source)

        db.commit()
        db.refresh(event)

        return event

    except Exception:
        db.rollback()
        raise


def get_event(db: Session, event_id: int):

    return db.get(Event, event_id)


def list_events(
    db: Session,
    skip: int = 0,
    limit: int = 20
):

    query = (
        select(Event)
        .order_by(Event.id.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(query).all())


def get_event_sources(db: Session, event_id: int):

    query = (
        select(Source)
        .where(Source.event_id == event_id)
        .order_by(Source.id.asc())
    )

    return list(db.scalars(query).all())
