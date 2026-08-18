# rag-service

FastAPI backend for retrieval-augmented generation. Ingest documents, query them with a grounded LLM answer, and run ragas evaluations — all through a JSON API.

## What's here

```
app/
  main.py          — FastAPI app, /health endpoint, lifespan hooks
  config.py        — pydantic-settings configuration (env vars + .env)
  auth/jwt.py      — JWT encode/decode, Bearer token dependency
  api/routes/      — /ingest, /query, /eval route stubs
  api/deps.py      — current_user_id dependency
  db/models.py     — Document and Chunk ORM models (pgvector embedding column)
  db/session.py    — async SQLAlchemy engine + session factory
  rag/embedder.py  — OpenAI embeddings API wrapper
  rag/retriever.py — pgvector cosine similarity search (stub)
  rag/generator.py — OpenAI chat completion for answer generation (stub)
  evals/harness.py — ragas evaluation harness (stub)
alembic/           — migration environment (migrations added next)
tests/             — test suite (added next)
Dockerfile
```

## Stack

- FastAPI + uvicorn
- PostgreSQL + pgvector (vector similarity search)
- SQLAlchemy 2 async + Alembic migrations
- OpenAI API (embeddings: `text-embedding-3-small`, chat: `gpt-4o-mini`)
- ragas (faithfulness + answer relevance metrics)
- JWT auth via `python-jose`

## Run locally

```bash
cp .env.example .env
# fill in DATABASE_URL and OPENAI_API_KEY

pip install -r requirements.txt
uvicorn app.main:app --reload
```

OpenAPI docs at `http://localhost:8000/docs`.

## Migrations

```bash
DATABASE_URL=postgresql+asyncpg://... alembic upgrade head
```

## Test

```bash
pytest
```

Coverage target: 80% on core routes and retrieval logic.
