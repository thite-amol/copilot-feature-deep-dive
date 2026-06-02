---
applyTo: "**/*.py"
---

# Python Instructions

## General
- Use Python 3.11+ style type hints; prefer modern built-in generics (`list[str]`, `dict[str, Any]`, `str | None`).
- Avoid bare containers like `dict` or `list` unless truly unconstrained.
- Follow PEP 8.
- Use `from __future__ import annotations` only if needed.
- Keep functions small and focused.
- Prefer simple, readable code over clever abstractions.
- Avoid broad exception handling unless justified.

## Docstrings

Follow the **Google Python docstring style** (see `docstring.instructions.md` for the full reference).

Key rules:
- Use `"""` (never `'''`). Docstring must be the first statement.
- Every public module, class, and function must have a docstring.
- **One-liner** for trivial/obvious functions; **multi-line** otherwise.
- Multi-line structure: summary line (≤80 chars, ends with punctuation) → blank line → optional detail → sections.
- Section order: `Args:` → `Returns:` → `Raises:` → `Yields:` → `Attributes:`.
- If type annotations are present, omit types from `Args:`/`Returns:` — don't duplicate.
- `Attributes:` section: for regular classes, document public non-property attrs. For Pydantic models, omit — `Field(description=...)` is the single source of truth.
- Internal helpers and validators: one-line docstring only.

## Async
- `async def` routes: use **only** non-blocking I/O (`await` calls). Never call `time.sleep()` or other blocking operations inside an async function.
- `def` routes (sync): use for blocking I/O — FastAPI runs them in a threadpool automatically.
- For CPU-intensive work, offload to Celery or `multiprocessing`.
- When using a sync-only SDK inside an async context, wrap calls with `run_in_threadpool`.

## Logging
- Use Python's `logging` module (or `structlog`) for structured output.
- Log at appropriate levels: `INFO` for normal operations, `WARNING` for potential issues, `ERROR` for failures.
- Include context in log messages: request IDs, client identifiers, timestamps.
- Avoid logging in tight loops or high-frequency paths.