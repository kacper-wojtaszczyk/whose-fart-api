# whose-fart-api

Lagrangian particle dispersion and source apportionment API. Sibling project to Buttprint API in the Climacterium ecosystem.

## Status

Early stage

## Prerequisites

- Python 3.14
- [uv](https://github.com/astral-sh/uv)

## Setup

```bash
uv sync
cp .env.example .env
```

## Run

```bash
uv run uvicorn whose_fart.main:app --reload
```

Server boots on http://localhost:8000. OpenAPI docs at http://localhost:8000/docs.

## Test

```bash
uv run pytest
```

## Lint and type-check

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src tests
```

## Project structure

```
src/whose_fart/
├── main.py            # ASGI app factory + lifespan
├── config.py          # pydantic-settings configuration
├── logging_setup.py   # structlog logging configuration
└── api/
    ├── router.py      # top-level APIRouter aggregator
    └── health.py      # /health endpoint
tests/
├── conftest.py        # pytest fixtures (httpx AsyncClient + ASGITransport)
└── test_health.py     # /health endpoint tests
```
