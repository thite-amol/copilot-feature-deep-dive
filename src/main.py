"""FastAPI application entry point.

Startup order matters:
1. ``setup_logging()`` — must run first so all subsequent log calls are captured.
2. ``app`` creation.
3. Middleware registration (LIFO: last added = outermost).
4. Exception handler registration.
5. Router mounting.
6. System endpoint declaration (``/health``).
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ── 1. Configure logging before anything else ─────────────────────────────────
from src.log import get_logger, setup_logging

setup_logging()
_logger = get_logger(__name__)

# ── Remaining imports (after logging is ready) ────────────────────────────────
from src.api.v1.router import v1_router
from src.config import settings
from src.exceptions import register_exception_handlers
from src.middleware import CorrelationIDMiddleware, TimingMiddleware
from src.schemas import HealthResponse

# ── 2. Application ────────────────────────────────────────────────────────────
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── 3. Middleware (LIFO — last added = outermost) ─────────────────────────────
app.add_middleware(TimingMiddleware)  # inner  → adds X-Process-Time
app.add_middleware(CorrelationIDMiddleware)  # outer  → adds X-Correlation-ID
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── 4. Exception handlers ─────────────────────────────────────────────────────
register_exception_handlers(app)

# ── 5. Domain routers ─────────────────────────────────────────────────────────
app.include_router(v1_router)

# ── 6. System endpoints ───────────────────────────────────────────────────────


@app.get("/health", response_model=HealthResponse, status_code=200, tags=["health"])
async def health_check() -> HealthResponse:
    """Return the current health status of the service.

    Returns:
        A HealthResponse with ``status='ok'`` when the service is operational.
    """
    return HealthResponse(status="ok")


_logger.info(
    "Application ready",
    environment=settings.environment,
    log_level=settings.log_level,
    debug=settings.debug,
)
