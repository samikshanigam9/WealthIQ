from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.models import Source


def find_existing_source(
    db: Session,
    event_id: int,
    url: str,
    content_hash: str | None = None
):

    query = select(Source).where(
        Source.event_id == event_id,
        Source.url == url
    )

    existing = db.scalars(query).first()

    if existing:
        return existing

    if content_hash:

        query = select(Source).where(
            Source.event_id == event_id,
            Source.content_hash == content_hash
        )

        return db.scalars(query).first()

    return None


def save_source(
    db: Session,
    event_id: int,
    source_data: dict
):

    existing = find_existing_source(
        db,
        event_id,
        source_data["url"],
        source_data.get("content_hash")
    )

    if existing:
        return existing

    source = Source(
        event_id=event_id,
        title=source_data.get("title") or "Untitled source",
        url=source_data["url"],
        source_type=source_data.get(
            "source_type", "other"
        ),
        content_hash=source_data.get("content_hash")
    )

    db.add(source)

    try:

        db.commit()
        db.refresh(source)

        return source

    except Exception:

        db.rollback()
        raise
