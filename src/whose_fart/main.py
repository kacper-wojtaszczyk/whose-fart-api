from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI

from whose_fart.api.router import api_router
from whose_fart.config import get_settings
from whose_fart.logging_setup import configure_logging


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Application startup and shutdown hooks."""
    settings = get_settings()
    configure_logging(
        level=settings.log_level,
        json_output=settings.environment != "local",
    )
    log = structlog.get_logger()
    log.info("application starting", environment=settings.environment)

    # Future startup hooks land here:
    #   - Wind source client initialisation
    #   - Country polygon loading
    #   - Cache warmup

    yield

    log.info("application shutting down")
    # Future shutdown hooks land here:
    #   - HTTP client connection pool closure
    #   - Cache flush


app = FastAPI(
    title="Whose Fart Is It Anyway",
    description="Lagrangian particle dispersion + source apportionment API.",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(api_router)
