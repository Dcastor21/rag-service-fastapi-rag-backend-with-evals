"""Text embedding via the OpenAI embeddings API."""

from openai import AsyncOpenAI

from app.config import get_settings


async def embed_texts(texts: list[str]) -> list[list[float]]:
    """Return embeddings for a batch of text strings.

    Args:
        texts: Non-empty list of strings to embed. Each string is
            truncated to the model's context window by the API.

    Returns:
        A list of float vectors, one per input string, in the same order.

    Raises:
        openai.OpenAIError: On any API error (auth, quota, timeout).
    """
    settings = get_settings()
    client = AsyncOpenAI(api_key=settings.openai_api_key)
    response = await client.embeddings.create(
        model=settings.embedding_model,
        input=texts,
    )
    return [item.embedding for item in response.data]


async def embed_query(text: str) -> list[float]:
    """Return a single embedding vector for a query string.

    A thin wrapper around :func:`embed_texts` for single-string usage.

    Args:
        text: The query string.

    Returns:
        A float vector of length 1536 (for ``text-embedding-3-small``).
    """
    vectors = await embed_texts([text])
    return vectors[0]
