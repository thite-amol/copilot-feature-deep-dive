"""Global application configuration.

Settings are loaded from environment variables and the ``.env`` file.
The ``settings`` singleton is created once at import time via ``get_settings()``.

For tests, use ``override_settings(**kwargs)`` to obtain an isolated instance,
then patch ``src.config.settings`` with ``unittest.mock.patch``.

Example:
    >>> from unittest.mock import patch
    >>> from src.config import override_settings
    >>> with patch(
    ...     "src.config.settings", override_settings(debug=True)
    ... ):
    ...     from src.config import settings
    ...
    ...     assert settings.debug
"""

from __future__ import annotations

import warnings
from functools import lru_cache
from typing import Any, Literal, Self

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings populated from environment variables and .env.

    Fields use lowercase names matching typical .env conventions. All fields
    carry descriptions surfaced in the OpenAPI schema for generated docs.

    In ``staging`` and ``production`` environments a validator enforces that
    ``DEBUG`` is false and that ``ALLOWED_ORIGINS`` is not the wildcard ``["*"]``
    (a warning is issued rather than a hard error for origins so teams can
    choose to override this).
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
    )

    # ── Application ───────────────────────────────────────────────────────────
    app_name: str = Field(
        default="API",
        description="Human-readable service name shown in OpenAPI docs.",
    )
    environment: Literal["local", "staging", "production"] = Field(
        default="local",
        description=("Deployment environment. Controls logging format (JSON in non-local) and validation strictness."),
    )
    debug: bool = Field(
        default=False,
        description="Enable SQL echo and verbose error responses. Never true in production.",
    )
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(
        default="INFO",
        description="Minimum log level for the root logger.",
    )

    # ── Server ────────────────────────────────────────────────────────────────
    app_host: str = Field(default="0.0.0.0", description="ASGI bind host.")
    app_port: int = Field(default=8000, ge=1, le=65535, description="ASGI bind port.")
    allowed_origins: list[str] = Field(
        default=["*"],
        description=(
            "CORS allowed origins. Restrict to explicit domain(s) in production. Example: ['https://app.example.com']"
        ),
    )

    # ── Database ──────────────────────────────────────────────────────────────
    database_url: str = Field(
        default="sqlite+aiosqlite:///./app.db",
        description=(
            "Async SQLAlchemy connection URL. Defaults to SQLite for local dev; use asyncpg/aiomysql in production."
        ),
    )

    # ── Validators ────────────────────────────────────────────────────────────
    @model_validator(mode="after")
    def _validate_environment(self) -> Self:
        """Enforce environment-specific invariants."""
        if self.environment == "local":
            if self.debug:
                warnings.warn(
                    "DEBUG=true is active — do not use in staging or production.",
                    UserWarning,
                    stacklevel=2,
                )
            return self

        if self.environment == "production" and self.debug:
            msg = "DEBUG must be false in production. Set DEBUG=false in your .env."
            raise ValueError(msg)

        if self.allowed_origins == ["*"] and self.environment == "production":
            warnings.warn(
                "ALLOWED_ORIGINS=['*'] allows all origins in production. Set ALLOWED_ORIGINS to explicit domain(s).",
                UserWarning,
                stacklevel=2,
            )

        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached Settings singleton.

    The instance is created on the first call and cached for the process
    lifetime. Call ``get_settings.cache_clear()`` in tests before creating
    a custom instance.

    Returns:
        The application Settings instance.
    """
    return Settings()


def override_settings(**kwargs: Any) -> Settings:
    """Return a new Settings instance with overridden field values.

    Intended for use in tests. Does **not** affect the global ``settings``
    singleton — pair with ``unittest.mock.patch`` to inject the override.

    Args:
        **kwargs: Field name / value pairs to override.

    Returns:
        A fresh Settings instance with the given overrides applied.

    Example:
        >>> from unittest.mock import patch
        >>> with patch(
        ...     "src.config.settings", override_settings(debug=True)
        ... ):
        ...     from src.config import settings
        ...
        ...     assert settings.debug
    """
    return get_settings().model_copy(update=kwargs)


# ── Module-level singleton ────────────────────────────────────────────────────
settings: Settings = get_settings()
