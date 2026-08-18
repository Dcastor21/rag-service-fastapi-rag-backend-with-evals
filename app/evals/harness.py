"""ragas evaluation harness for faithfulness and answer relevance."""

from __future__ import annotations

import json
from pathlib import Path
from typing import TypedDict


class EvalSample(TypedDict):
    """One row in the evaluation dataset."""

    question: str
    ground_truth: str
    contexts: list[str]  # retrieved chunk texts
    answer: str          # model-generated answer


def load_dataset(path: str | Path) -> list[EvalSample]:
    """Load an evaluation dataset from a JSON file.

    The file must be a JSON array of objects each matching
    :class:`EvalSample`.

    Args:
        path: Filesystem path to the ``.json`` dataset file.

    Returns:
        A list of evaluation samples.

    Raises:
        FileNotFoundError: If *path* does not exist.
        ValueError: If the JSON does not contain a list.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"eval dataset not found: {p}")
    data = json.loads(p.read_text())
    if not isinstance(data, list):
        raise ValueError("eval dataset must be a JSON array")
    return data  # type: ignore[return-value]


async def run_ragas_eval(samples: list[EvalSample]) -> dict[str, float]:
    """Run ragas faithfulness and answer_relevance on *samples*.

    Args:
        samples: List of evaluation samples, each containing a question,
            ground truth answer, retrieved contexts, and model-generated answer.

    Returns:
        Dict with keys ``"faithfulness"`` and ``"answer_relevance"``,
        each a float in [0, 1].

    Raises:
        ValueError: If *samples* is empty.
    """
    ...
