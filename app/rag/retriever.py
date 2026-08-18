"""Chunk retrieval via pgvector cosine similarity search."""

import uuid

from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Chunk
from app.config import get_settings


async def retrieve_chunks(
    query_embedding: list[float],
    owner_id: str,
    db: AsyncSession,
    top_k: int | None = None,
) -> list[Chunk]:
    """Return the top-k chunks most similar to *query_embedding*.

    Only chunks belonging to documents owned by *owner_id* are searched,
    enforcing per-user document scoping.

    Args:
        query_embedding: The query vector (same dimension as stored embeddings).
        owner_id: User identifier used to scope the search.
        db: An open async database session.
        top_k: Number of results to return. Defaults to ``settings.top_k``.

    Returns:
        A list of :class:`~app.db.models.Chunk` ORM instances ordered by
        cosine distance (closest first).
    """
    ...


async def retrieve_by_document(
    query_embedding: list[float],
    document_id: uuid.UUID,
    owner_id: str,
    db: AsyncSession,
    top_k: int | None = None,
) -> list[Chunk]:
    """Return top-k chunks from a specific document.

    Identical to :func:`retrieve_chunks` but scoped to a single document.

    Args:
        query_embedding: The query vector.
        document_id: UUID of the document to search within.
        owner_id: Must match the document's ``owner_id`` (access check).
        db: An open async database session.
        top_k: Number of results. Defaults to ``settings.top_k``.

    Returns:
        Ordered list of matching :class:`~app.db.models.Chunk` instances.
    """
    ...
