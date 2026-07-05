# ── Stage 1: Build ─────────────────────────────────────────────────────────────
# Install all runtime dependencies into /root/.local so Stage 2 can copy them.
FROM python:3.11-slim AS builder

WORKDIR /app

# Install build tools (needed for some native packages like psycopg2-binary)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install runtime dependencies into user-local prefix (avoids polluting system site-packages)
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Copy source and install the package itself (no deps — already installed above)
COPY pyproject.toml .
COPY src/ ./src/
RUN pip install --no-cache-dir --user -e . --no-deps


# ── Stage 2: Production ────────────────────────────────────────────────────────
# Lean image — no build tools, no dev packages.
FROM python:3.11-slim AS production

WORKDIR /app

# Security: run as a non-root user
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

# Copy only the installed packages and application source from the builder
COPY --from=builder /root/.local /home/appuser/.local
COPY --from=builder /app/src ./src
COPY --from=builder /app/pyproject.toml .

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/home/appuser/.local/bin:$PATH"

# Drop privileges before running the process
USER appuser

EXPOSE 8000

# Health check — relies on the /health endpoint defined in src/main.py
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
