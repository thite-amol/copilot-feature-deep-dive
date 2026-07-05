"""Global exception hierarchy and HTTP exception handlers.

Exception hierarchy
-------------------
``AppError(HTTPException)`` is the HTTP-aware base for all domain exceptions.
Domain modules subclass ``AppError`` — never raise bare ``HTTPException`` in
route handlers.

Convenience subclasses for the most common HTTP errors are provided here.
Domain-specific exceptions live in ``src/{domain}/exceptions.py``.

HTTP mapping
------------
A global ``Exception`` handler is registered by ``register_exception_handlers``
to return sanitised 500 responses for any unhandled exception, preventing
stack traces from leaking to callers.
"""

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse

from src.log import get_logger

_logger = get_logger(__name__)


# ── Base ──────────────────────────────────────────────────────────────────────


class AppError(HTTPException):
    """Base class for all domain-specific HTTP exceptions.

    Subclass this instead of raising bare ``HTTPException`` directly in route
    handlers. Domain exception modules (``src/{domain}/exceptions.py``) should
    define their own subclasses with fixed ``status_code`` values.

    Example:
        >>> class TodoNotFoundError(AppError):
        ...     def __init__(self, todo_id: int) -> None:
        ...         super().__init__(
        ...             status_code=404,
        ...             detail=f"Todo {todo_id} not found.",
        ...         )
    """


# ── Convenience subclasses ────────────────────────────────────────────────────


class NotFoundError(AppError):
    """Resource not found — HTTP 404."""

    def __init__(self, detail: str = "Not found.") -> None:
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


class UnprocessableError(AppError):
    """Semantic validation failure — HTTP 422."""

    def __init__(self, detail: str = "Unprocessable entity.") -> None:
        super().__init__(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail)


class UnauthorizedError(AppError):
    """Missing or invalid authentication credentials — HTTP 401."""

    def __init__(self, detail: str = "Unauthorized.") -> None:
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class ForbiddenError(AppError):
    """Authenticated but not authorised to perform this action — HTTP 403."""

    def __init__(self, detail: str = "Forbidden.") -> None:
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)


class ConflictError(AppError):
    """Resource conflict (e.g. duplicate key) — HTTP 409."""

    def __init__(self, detail: str = "Conflict.") -> None:
        super().__init__(status_code=status.HTTP_409_CONFLICT, detail=detail)


# ── Handlers ──────────────────────────────────────────────────────────────────


async def _global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle all unhandled exceptions with a sanitised 500 response.

    Logs the full traceback server-side. Returns a generic message to the
    caller to avoid leaking internal details.

    Args:
        request: The incoming HTTP request.
        exc: The unhandled exception.

    Returns:
        A JSONResponse with status 500 and a generic error message.
    """
    _logger.exception(
        "Unhandled exception",
        method=request.method,
        path=request.url.path,
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error."},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register all global exception handlers on the FastAPI application.

    Call once during application startup, after ``app`` is created. Domain
    modules that need additional handlers should add them here or call
    ``app.add_exception_handler`` themselves.

    Args:
        app: The FastAPI application instance.
    """
    app.add_exception_handler(Exception, _global_exception_handler)
