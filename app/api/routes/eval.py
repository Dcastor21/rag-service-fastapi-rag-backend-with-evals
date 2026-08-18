"""POST /eval — run ragas evaluation against the current index."""

from pydantic import BaseModel
from fastapi import APIRouter, status

router = APIRouter()


class EvalRequest(BaseModel):
    """Request body for the /eval endpoint."""

    dataset_path: str | None = None  # defaults to settings.eval_dataset_path


class EvalResponse(BaseModel):
    """Evaluation results returned by the /eval endpoint."""

    faithfulness: float
    answer_relevance: float
    sample_count: int


@router.post("/", response_model=EvalResponse, status_code=status.HTTP_200_OK)
async def run_eval(body: EvalRequest) -> EvalResponse:
    """Run ragas faithfulness and answer_relevance metrics on the eval dataset.

    Args:
        body: Optional path override for the evaluation dataset JSON file.

    Returns:
        ``EvalResponse`` with per-metric float scores and number of samples.

    Raises:
        HTTPException 404: If the dataset file is not found at the given path.
    """
    ...
