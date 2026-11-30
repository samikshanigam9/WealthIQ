import time
from datetime import datetime, timezone
from threading import Lock

from sqlalchemy import select

from backend.config import settings
from backend.database.models import (
    Event, ResearchRun, CostLog, Source
)
from backend.orchestration.workflow import ResearchWorkflow
from backend.services.live_guard import LiveGuard, active_guard
from backend.services.cache_service import (
    build_cache_key,
    get_cached_result,
    save_cached_result
)

execution_lock = Lock()


def execute_live(db, run_id):

    if not settings.LIVE_RESEARCH_ENABLED:
        raise RuntimeError("Live execution is disabled")

    if not settings.LLM_API_KEY or not settings.SEARCH_API_KEY:
        raise RuntimeError("Provider credentials are missing")

    with execution_lock:
        return execute_guarded(db, run_id)


def execute_guarded(db, run_id):

    start = time.perf_counter()

    db.expire_all()
    run = db.get(ResearchRun, run_id)

    if run is None or run.status != "pending":
        raise ValueError("Run is not pending")

    event = db.get(Event, run.event_id)

    source_urls = sorted(
        db.scalars(
            select(Source.url).where(Source.event_id == event.id)
        ).all()
    )

    cache_key = build_cache_key({
        "event_id": event.id,
        "company_name": event.company_name,
        "event_name": event.event_name,
        "event_type": event.event_type,
        "event_date": str(event.event_date),
        "source_urls": source_urls,
        "pipeline": "live-v2"
    })

    guard = LiveGuard()

    cached = get_cached_result(db, cache_key)

    if cached is not None:
        run.result = cached
        run.status = "partial"
        run.current_stage = "awaiting_manual_review"
        run.cache_hit = True
        run.completed_at = datetime.now(
            timezone.utc
        ).replace(tzinfo=None)
        run.runtime_seconds = round(
            time.perf_counter() - start, 3
        )
        db.commit()

        return {
            "run_id": run.id,
            "status": run.status,
            "cache_hit": True,
            "result": run.result
        }

    context_token = active_guard.set(guard)

    try:
        result = ResearchWorkflow(db).execute(run_id)
    finally:
        active_guard.reset(context_token)

    run = db.get(ResearchRun, run_id)

    if guard.search_calls:
        db.add(CostLog(
            run_id=run_id,
            agent_name="research_agent",
            operation="search",
            model_name="tavily",
            input_tokens=0,
            output_tokens=0,
            cost_usd=0,
            cache_hit=False
        ))

    payload = dict(run.result or {})
    payload["execution_limits"] = guard.summary()
    payload["budget_enforced"] = True
    payload["budget_scope"] = (
        "Free-tier monetary pricing and per-run call limits"
    )

    run.result = payload
    db.commit()

    if run.status == "partial" and payload.get("records"):

        refreshed_urls = sorted(
            db.scalars(
                select(Source.url).where(Source.event_id == event.id)
            ).all()
        )

        cache_key = build_cache_key({
            "event_id": event.id,
            "company_name": event.company_name,
            "event_name": event.event_name,
            "event_type": event.event_type,
            "event_date": str(event.event_date),
            "source_urls": refreshed_urls,
            "pipeline": "live-v2"
        })

        save_cached_result(db, cache_key, payload)

    result["result"] = payload
    result["cache_hit"] = False

    return result
