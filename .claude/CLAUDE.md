# CLAUDE.md

This file provides guidance to Claude Code when working in the Whose Fart API repository.

## What This Is

Python + FastAPI service. Sits between (eventual) FE and the private Jackfruit data API:

```
Browser (eventual FE) → Whose Fart API (this, public) → Jackfruit (private network)
```

Answers *"whose fart am I smelling"* by tracing air parcels backward through the wind field and returning a structured source attribution: which countries or regions contributed to the air at the query point, in what fractions, with what transit times. Underlying technique: Lagrangian particle dispersion + source apportionment.

Sibling in role to Buttprint API, the other public-facing consumer of Jackfruit's data.

## Status

Early stage. The repository is freshly cloned. Concrete architecture, module layout, API contract, command list, and code-review guardrails will fill in here as design decisions are made. **For now this doc captures framing and conventions only.**

## Committed properties

- **Lineage is mandatory.** Every attribution response propagates upstream `catalog_id` references received from Jackfruit. Jackfruit's data is licensed under terms that require provenance to be carried through the chain; this service must honour that contract.
- **Both directions in scope, backward prioritised.** "Whose fart am I smelling" (backward) ships first; "where is your fart going" (forward) follows. Module boundaries should be designed for both from day one.
- **Failure-mode posture deferred** to a shared design pass with Buttprint API in the same milestone.
- **EU coverage.** Same bounding box as Jackfruit (currently `30°N–72°N, 25°W–45°E`). Treated as Jackfruit's contract, never hardcoded here.

## Tech stack

- Python 3.14
- FastAPI + Pydantic v2
- SQLAlchemy 2.0 async + asyncpg + Alembic
- PostgreSQL + PostGIS (via GeoAlchemy2)
- Redis (async client)
- numpy + scipy + shapely 2.x
- xarray for wind-chunk handling (chunks arrive pre-parsed from Jackfruit; this service does not parse GRIB)
- httpx (async HTTP to Jackfruit)
- OpenTelemetry instrumentation
- pytest + pytest-asyncio + testcontainers
- typer (CLI for offline ensemble runs)
- numba (deferred; reach for it only if profiling justifies it)

Package manager: **uv** (not pip). Versions are not pinned in this doc; `uv sync` resolves latest. **Always verify latest dependency versions online before adding to `pyproject.toml`.**

## Python conventions

- Type hints for all public functions and class members
- Pydantic v2 idioms: `Annotated[T, Field(...)]`, custom validators, `model_config = ConfigDict(...)` rather than v1-style `Config` class
- `typing.Protocol` for read-mostly interfaces; `abc.ABC` only when shared concrete behaviour exists
- Async-first wherever I/O is involved; `lifespan` context manager for startup/shutdown (not the deprecated `@app.on_event`)
- Pure functions for math; isolate I/O at the edges
- Frozen `@dataclass(frozen=True, slots=True)` or Pydantic models for domain types — never plain dicts in inter-module APIs
- Generators / `AsyncIterator` for streaming results, not "build a list then return" when the result can be large
- Exhaustive `match` statements for sealed-union dispatch where it improves readability
- `# OPTIMISE:` comments at module boundaries where v2 vectorisation or parallelism is anticipated. Clean OOP first; optimise where measurement justifies it.

## What this service does NOT do

- **Parse GRIB files.** That is Jackfruit's responsibility.
- **Talk to ECMWF Open Data or Copernicus ADS directly.** Wind data flows through Jackfruit.
- **Hardcode the EU bounding box.** The bbox is Jackfruit's contract.
- **Persist raw atmospheric data.** Jackfruit is the system of record. This service caches *derived* results (trajectories, attributions) only.

## External dependencies

- Jackfruit's wind-chunk API is accessed over the network (HTTP, possibly gRPC), never by importing Jackfruit code
- Local development against a real Jackfruit instance happens via docker-compose or a live cluster

## Commands

To be added once `pyproject.toml` and the project skeleton land. Expect the standard uv flow (`uv sync`, `uv run pytest`, `uv run uvicorn ...`).

## Code review

To be filled in once concrete code patterns emerge. For now, defer to general Python conventions above.
