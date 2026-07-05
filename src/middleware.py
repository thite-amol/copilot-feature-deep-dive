"""Application middleware: correlation ID propagation and request timing.

Middleware registration order in FastAPI/Starlette is LIFO — the last
middleware added wraps the outermost layer. Register in ``main.py`` in this
order so that ``CorrelationIDMiddleware`` is outermost (first to handle the
request, last to handle the response):

    app.add_middleware(TimingMiddleware)          # inner
    app.add_middleware(CorrelationIDMiddleware)   # outer

The correlation ID is stored in a ``ContextVar`` and automatically bound to
every structlog log entry via ``structlog.contextvars``. Consumers can read
it at any point with ``get_correlation_id()``.
"""

from __future__ import annotations

import time
import uuid
from collections.abc import Awaitable, Callable
from contextvars import ContextVar

import structlog
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

_CORRELATION_ID_HEADER = "X-Correlation-ID"

#: ContextVar that holds the correlation ID for the current request.
#: Automatically cleared between requests because ASGI tasks are isolated.
_correlation_id_var: ContextVar[str] = ContextVar("correlation_id", default="")


def get_correlation_id() -> str:
    """Return the correlation ID for the current request context.

    Returns an empty string if called outside a request context.

    Returns:
        The UUID-based correlation ID string for this request.
    """
    return _correlation_id_var.get()


class CorrelationIDMiddleware(BaseHTTPMiddleware):
    """Extract or generate ``X-Correlation-ID`` and bind it to structlog context.

    - If the incoming request carries ``X-Correlation-ID``, that value is
      reused (allows trace propagation across services).
    - If the header is absent, a new UUID is generated.
    - The ID is set in the ContextVar and bound to structlog contextvars so
      it appears automatically in every log entry for this request.
    - The ID is echoed back in the response ``X-Correlation-ID`` header.
    """

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        """Propagate correlation ID through the full request lifecycle.

        Args:
            request: The incoming HTTP request.
            call_next: The next handler or middleware in the chain.

        Returns:
            The response with ``X-Correlation-ID`` set in its headers.
        """
        cid = request.headers.get(_CORRELATION_ID_HEADER) or str(uuid.uuid4())
        _correlation_id_var.set(cid)
        structlog.contextvars.bind_contextvars(correlation_id=cid)

        try:
            response = await call_next(request)
        finally:
            structlog.contextvars.unbind_contextvars("correlation_id")

        response.headers[_CORRELATION_ID_HEADER] = cid
        return response


class TimingMiddleware(BaseHTTPMiddleware):
    """Add ``X-Process-Time`` header to every response.

    Reports the total handler time in milliseconds, allowing clients and
    monitoring tools to track latency without additional instrumentation.
    """

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        """Measure request processing time and expose it as a response header.

        Args:
            request: The incoming HTTP request.
            call_next: The next handler or middleware in the chain.

        Returns:
            The response with ``X-Process-Time`` set in its headers.
        """
        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start) * 1_000
        response.headers["X-Process-Time"] = f"{elapsed_ms:.2f}ms"
        return response
