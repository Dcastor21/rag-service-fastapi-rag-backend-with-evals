"""FastAPI application entry point."""

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage startup and shutdown events.

    On startup: initialise the database connection pool.
    On shutdown: close the pool gracefully.
    """
    # db engine setup added in later commit
    yield


def create_app() -> FastAPI:
    """Build and return the configured FastAPI application.

    Registers all route groups, middleware, and the lifespan context.
    """
    settings = get_settings()  # noqa: F841

    app = FastAPI(
        title="RAG Service",
        description=(
            "Retrieval-augmented generation API. "
            "POST documents to /ingest, query them at /query, "
            "and run ragas evaluations at /eval."
        ),
        version="0.1.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers registered here as they are implemented
    # from app.api.routes import ingest, query, eval as eval_router
    # app.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
    # app.include_router(query.router, prefix="/query", tags=["query"])
    # app.include_router(eval_router.router, prefix="/eval", tags=["eval"])

    @app.get("/health", tags=["meta"])
    async def health() -> dict:
        """Return service health status."""
        return {"status": "ok"}

    return app


app = create_app()
