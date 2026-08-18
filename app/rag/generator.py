"""Answer generation from retrieved context via the OpenAI chat API."""

from openai import AsyncOpenAI

from app.config import get_settings

_SYSTEM_PROMPT = (
    "You are a helpful assistant. Answer the user's question using ONLY the "
    "provided context. If the context does not contain enough information, "
    "say so — do not fabricate an answer."
)


async def generate_answer(question: str, context_chunks: list[str]) -> str:
    """Generate a grounded answer using retrieved context chunks.

    Args:
        question: The user's original question string.
        context_chunks: Ordered list of chunk text strings retrieved from
            the vector store. Passed verbatim to the LLM context window.

    Returns:
        The model's text answer as a plain string.

    Raises:
        openai.OpenAIError: On any API error (auth, quota, timeout).
    """
    ...


async def build_context_string(chunks: list[str]) -> str:
    """Join chunk texts into a single formatted context block.

    Args:
        chunks: Ordered list of chunk text strings.

    Returns:
        A newline-separated string with each chunk prefixed by an index.
    """
    lines = [f"[{i + 1}] {chunk.strip()}" for i, chunk in enumerate(chunks)]
    return "\n\n".join(lines)
