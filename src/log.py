"""Centralised structured logging configuration.

Uses **structlog** as the logging layer.

- ``local`` environment → coloured console output (human-readable)
- ``staging`` / ``production`` → JSON output (machine-parseable, ingest-ready)

Call ``setup_logging()`` once at application startup (before creating loggers).
All modules should obtain loggers via ``get_logger(__name__)``.

Example:
    >>> from src.log import get_logger
    >>> logger = get_logger(__name__)
    >>> logger.info("Todo created", todo_id=42, title="Buy milk")
"""

from __future__ import annotations

import logging
import sys
from typing import Any, cast

import structlog

_configured: bool = False

#: Third-party loggers suppressed to WARNING to reduce noise in all environments.
_NOISY_LOGGERS = [
    "uvicorn.access",
    "httpx",
    "httpcore",
    "urllib3",
    "asyncio",
]


def setup_logging(
    log_level: str | None = None,
    *,
    json_output: bool | None = None,
) -> None:
    """Configure structlog for the application.

    Safe to call multiple times — subsequent calls are no-ops unless
    ``force=True`` is added in future. Reads ``settings.log_level`` and
    ``settings.environment`` by default; parameters override these values.

    Args:
        log_level: Override the log level (e.g. ``"DEBUG"``). If omitted,
            reads ``settings.log_level``.
        json_output: Force JSON (``True``) or console (``False``) renderer.
            If omitted, JSON is used in non-local environments.
    """
    global _configured
    if _configured:
        return

    # Import here to avoid circular import at module load time
    from src.config import settings as _settings

    level_name = log_level or _settings.log_level
    level = getattr(logging, level_name.upper(), logging.INFO)

    if json_output is None:
        json_output = _settings.environment != "local"

    # Suppress noisy third-party loggers
    for name in _NOISY_LOGGERS:
        logging.getLogger(name).setLevel(logging.WARNING)

    # Shared pre-processors applied in both JSON and console modes
    shared_processors: list[Any] = [
        structlog.contextvars.merge_contextvars,  # injects correlation_id etc.
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.UnicodeDecoder(),
    ]

    structlog.configure(
        processors=[
            *shared_processors,
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    renderer: Any = structlog.processors.JSONRenderer() if json_output else structlog.dev.ConsoleRenderer()

    formatter = structlog.stdlib.ProcessorFormatter(
        processors=[
            structlog.stdlib.ProcessorFormatter.remove_processors_meta,
            renderer,
        ],
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(level)

    _configured = True


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Return a bound structlog logger for the given module name.

    Calls ``setup_logging()`` if it has not been called yet, so it is safe
    to call at module level without an explicit ``setup_logging()`` first.

    Args:
        name: The logger name — pass ``__name__`` from the calling module.

    Returns:
        A structlog ``BoundLogger`` pre-bound to ``name``.

    Example:
        >>> logger = get_logger(__name__)
        >>> logger.info("Processing started", record_id="abc-123")
        >>> logger.warning("Retrying", attempt=2, max_attempts=3)
        >>> logger.exception("Unexpected failure", exc_info=True)
    """
    if not _configured:
        setup_logging()
    return cast(structlog.stdlib.BoundLogger, structlog.get_logger(name))
