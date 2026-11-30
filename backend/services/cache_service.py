import hashlib
import json

from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.config import settings
from backend.database.models import CacheEntry


CACHE_VERSION = "wealthiq-pipeline-v2"


def utc_now():

    return datetime.now(timezone.utc).replace(tzinfo=None)


def build_cache_key(event_data: dict):

    payload = {
        "version": CACHE_VERSION,
        "model": settings.LLM_MODEL,
        "max_sources": settings.MAX_SOURCES_PER_EVENT,
        "event": event_data
    }

    serialized = json.dumps(
        payload,
        sort_keys=True,
        default=str
    )

    return hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()


def get_cached_result(
    db: Session,
    cache_key: str
):

    if not settings.CACHE_ENABLED:
        return None

    entry = db.scalars(
        select(CacheEntry).where(
            CacheEntry.cache_key == cache_key
        )
    ).first()

    if entry is None:
        return None

    if entry.expires_at is None:
        return None

    if entry.expires_at <= utc_now():
        return None

    return entry.cached_data


def save_cached_result(
    db: Session,
    cache_key: str,
    result: dict
):

    if not settings.CACHE_ENABLED:
        return

    now = utc_now()

    expires_at = now + timedelta(
        hours=settings.CACHE_TTL_HOURS
    )

    entry = db.scalars(
        select(CacheEntry).where(
            CacheEntry.cache_key == cache_key
        )
    ).first()

    if entry is None:

        entry = CacheEntry(
            cache_key=cache_key,
            cached_data=result,
            created_at=now,
            expires_at=expires_at
        )

        db.add(entry)

    else:

        entry.cached_data = result
        entry.created_at = now
        entry.expires_at = expires_at

    try:

        db.commit()

    except Exception:

        db.rollback()
        raise
