"""POST /ingest — upload and index a document."""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

router = APIRouter()


@router.post("/", status_code=status.HTTP_202_ACCEPTED)
async def ingest_document(
    file: UploadFile,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Accept a document file, split it into chunks, embed, and store in pgvector.

    Args:
        file: The uploaded document. Supported types: plain text, PDF.
        db: Database session (injected).

    Returns:
        A dict with ``document_id`` and ``chunk_count`` keys.

    Raises:
        HTTPException 415: If the file type is not supported.
        HTTPException 422: If the file is empty.
    """
    ...
