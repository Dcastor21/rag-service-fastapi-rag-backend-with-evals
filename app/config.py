"""Application settings loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All runtime configuration for the RAG service.

    Values are read from environment variables (case-insensitive).
    A `.env` file in the project root is loaded automatically.
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # --- Database ---
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ragdb"

    # --- OpenAI ---
    openai_api_key: str = ""
    embedding_model: str = "text-embedding-3-small"
    chat_model: str = "gpt-4o-mini"

    # --- Auth / JWT ---
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    # --- Retrieval ---
    top_k: int = 5
    chunk_size: int = 512
    chunk_overlap: int = 64

    # --- Rate limiting ---
    rate_limit_per_minute: int = 30

    # --- Evals ---
    eval_dataset_path: str = "evals/dataset.json"


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance.

    Called as a FastAPI dependency — the cache means only one instance
    exists for the lifetime of the process.
    """
    return Settings()
