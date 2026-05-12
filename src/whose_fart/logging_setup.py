import logging

import structlog


def configure_logging(level: str = "INFO", json_output: bool = True) -> None:
    """Configure structlog with a processor pipeline.

    Args:
        level: Minimum log level (DEBUG, INFO, WARNING, ERROR).
        json_output: If True, emit JSON; if False, emit human-readable console output.
    """
    level_num: int = logging.getLevelNamesMapping()[level.upper()]

    shared_processors: list[structlog.types.Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
    ]

    renderer: structlog.types.Processor
    if json_output:
        renderer = structlog.processors.JSONRenderer()
    else:
        renderer = structlog.dev.ConsoleRenderer()

    structlog.configure(
        processors=[*shared_processors, renderer],
        wrapper_class=structlog.make_filtering_bound_logger(level_num),
        context_class=dict,
        cache_logger_on_first_use=True,
    )
