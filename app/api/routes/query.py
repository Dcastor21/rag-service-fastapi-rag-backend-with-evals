"""POST /query — answer a question from the user's indexed documents."""

from pydantic import BaseModel
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

router = APIRouter()


class QueryRequest(BaseModel):
    """Request body for the /query endpoint."""

    question: str
    document_id: str | None = None  # optional: restrict search to one document


class QueryResponse(BaseModel):
    """Response body for the /query endpoint."""

    answer: str
    sources: list[str]  # chunk texts used to generate the answer


@router.post("/", response_model=QueryResponse, status_code=status.HTTP_200_OK)
async def query_documents(
    body: QueryRequest,
    db: AsyncSession = Depends(get_db),
) -> QueryResponse:
    """Embed *question*, retrieve top-k chunks, and return a grounded answer.

    Args:
        body: Question string and optional document scope.
        db: Database session (injected).

    Returns:
        ``QueryResponse`` with the generated answer and source chunk texts.

    Raises:
        HTTPException 404: If the specified ``document_id`` does not exist
            or belongs to a different user.
    """
    ...
