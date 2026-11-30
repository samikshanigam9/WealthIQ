import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.config import settings

from backend.database.connection import (
    Base,
    engine,
    get_db
)

import backend.database.models

from backend.api.events import router as events_router
from backend.api.research import router as research_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    yield

    engine.dispose()


app = FastAPI(
    title="WealthIQ API",
    description=(
        "Evidence-backed financial event intelligence "
        "and research workflow for relationship managers."
    ),
    version=settings.APP_VERSION,
    lifespan=lifespan
)


from backend.security.auth import AccessProtectionMiddleware
app.add_middleware(AccessProtectionMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in os.getenv(
            "FRONTEND_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000"
        ).split(",")
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(events_router)
app.include_router(research_router)


@app.get("/", tags=["System"])
def root():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "documentation": "/docs"
    }


@app.get("/health", tags=["System"])
def health_check():

    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "environment": settings.APP_ENV
    }


@app.get("/health/database", tags=["System"])
def database_health(
    db: Session = Depends(get_db)
):

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "mysql",
            "connection": "successful"
        }

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )
