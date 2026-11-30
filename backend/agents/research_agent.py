from sqlalchemy import select
from backend.database.models import Source
import time

from sqlalchemy.orm import Session

from backend.config import settings
from backend.tools.search_tool import (
    search_web,
    build_event_queries
)
from backend.tools.source_ranker import rank_sources
from backend.tools.document_fetcher import fetch_document
from backend.services.source_service import save_source


class ResearchAgent:

    def __init__(self, db: Session):
        self.db = db

    def run(
        self,
        event,
        approved_company_hosts=None
    ) -> dict:

        start_time = time.perf_counter()

        discovered_sources = [
            {
                "url": source.url,
                "title": source.title,
                "search_score": 10
            }
            for source in self.db.scalars(
                select(Source).where(
                    Source.event_id == event.id
                )
            ).all()
        ]
        processed_sources = []
        warnings = []

        queries = build_event_queries(
            event.company_name,
            event.event_type,
            event.event_name
        )

        search_calls = 0

        for query in queries:

            try:

                search_calls += 1

                results = search_web(
                    query,
                    max_results=5
                )

                discovered_sources.extend(results)

            except Exception as error:

                warnings.append({
                    "stage": "search",
                    "query": query,
                    "error_type": type(error).__name__
                })

        ranked_sources = rank_sources(
            discovered_sources,
            approved_company_hosts
        )

        selected_sources = ranked_sources[
            :settings.MAX_SOURCES_PER_EVENT
        ]

        seen_hashes = set()

        for source in selected_sources:

            try:

                document = fetch_document(
                    source["url"],
                    approved_company_hosts
                )

                content_hash = document.get(
                    "content_hash"
                )

                if content_hash in seen_hashes:
                    continue

                if content_hash:
                    seen_hashes.add(content_hash)

                if not document.get("full_text", "").strip():

                    warnings.append({
                        "stage": "extraction",
                        "url": source["url"],
                        "error": "No extractable text"
                    })

                    continue

                source_record = save_source(
                    self.db,
                    event.id,
                    {
                        "title": (
                            document.get("title")
                            or source.get("title")
                        ),
                        "url": source["url"],
                        "source_type": source["source_type"],
                        "content_hash": content_hash
                    }
                )

                processed_sources.append({
                    "source_id": source_record.id,
                    "title": source_record.title,
                    "url": source["url"],
                    "source_type": source["source_type"],
                    "document_type": document["document_type"],
                    "priority": source["priority"],
                    "content_hash": content_hash,
                    "pages": document.get("pages", []),
                    "full_text": document["full_text"],
                    "truncated": document.get(
                        "truncated", False
                    )
                })

            except Exception as error:

                warnings.append({
                    "stage": "document_fetch",
                    "url": source["url"],
                    "error_type": type(error).__name__
                })

        runtime = time.perf_counter() - start_time

        if not processed_sources:
            status = "failed"
        elif warnings:
            status = "partial"
        else:
            status = "completed"

        return {
            "agent": "research_agent",
            "event_id": event.id,
            "status": status,
            "queries": queries,
            "search_calls": search_calls,
            "sources_discovered": len(ranked_sources),
            "sources_processed": len(processed_sources),
            "sources": processed_sources,
            "warnings": warnings,
            "runtime_seconds": round(runtime, 3)
        }
