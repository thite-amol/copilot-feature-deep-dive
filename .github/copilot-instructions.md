# Copilot Instructions for FastAPI Projects

You are assisting with a FastAPI backend application.

## Project Goals

- Build a clean, async FastAPI backend organized by domain.
- Use SQLAlchemy 2.0 async for database access (SQLite default; swap to asyncpg/aiomysql in production).
- Use Pydantic v2 for request and response validation.
- Use pytest + pytest-asyncio + httpx2 for automated tests.
- Use pre-commit tools for code quality.
- Generate clean, reviewable GitHub pull requests linked to Jira tickets.

## Dependency Management

- **Runtime dependencies** (`fastapi`, `sqlalchemy`, `pydantic`, etc.) live in `requirements.txt`.
- **Dev/test tools** (`pytest`, `ruff`, `mypy`, `pre-commit`, `httpx2`, etc.) live in `dev-requirements.txt`.
- `pyproject.toml` holds only package metadata and tool configuration — no `[project.dependencies]`.
- Install sequence:
  ```bash
  pip install -r requirements.txt
  pip install -r dev-requirements.txt
  pip install -e .
  pre-commit install
  ```

## Architecture Rules

- Keep route handlers thin — delegate entirely to the service layer.
- Organize code by **domain** under `src/{domain}/` (not by file type).
- The `src/api/` layer aggregates domain routers by version — no logic here.
- Global files: `src/database.py`, `src/main.py`, `src/schemas.py`, `src/config.py`, `src/exceptions.py`, `src/logging.py`, `src/middleware.py`.
- Put API routes in `src/{domain}/router.py`.
- Put Pydantic schemas in `src/{domain}/schemas.py`.
- Put SQLAlchemy models in `src/{domain}/models.py`.
- Put async database/session setup in `src/database.py`.
- Put business logic in `src/{domain}/service.py`.
- Put all SQL/ORM queries in `src/{domain}/repository.py`.
- Put tests under `tests/{domain}/`.
- `src/main.py` is the FastAPI app entry point.
- **System-level endpoints** (health, metrics, readiness) are mounted directly on `app` in `src/main.py` — they are NOT domains and do not get their own folder.
- **Global shared schemas** (e.g. `HealthResponse`) live in `src/schemas.py`, not in a domain schemas file.

## API Versioning Rules

- Version routers live at `src/api/v{N}/router.py`.
- Each version router **only** aggregates domain routers — no endpoint definitions.
- Domain routers use `APIRouter(prefix="/v1/{domain}", tags=["{domain}"])`.
- `src/main.py` mounts each version router: `app.include_router(v1_router)`.
- Introduce a new version only for breaking changes.

## FastAPI Rules

- Use explicit `response_model=` and `status_code=` on every route.
- Define domain-specific exception classes in `src/{domain}/exceptions.py` extending `AppError(HTTPException)` from `src/exceptions.py` — never raise bare `HTTPException` inline.
- Validate input using Pydantic with `Field` constraints (`min_length`, `ge`, `EmailStr`, etc.).
- Do not put SQL/database logic directly in route handlers.
- Every directory containing Python modules must have an `__init__.py` file.
- Prefix internal Pydantic base classes with `_` so they don't appear in OpenAPI schemas.
- Use the shared `CustomModel` from `src/schemas.py` as the base for all Pydantic models.

## Testing Rules

- Use pytest + pytest-asyncio.
- Add tests for success (2xx) and failure scenarios (4xx, 422).
- Use an isolated async in-memory SQLite database per test function.
- Override `get_db` via `app.dependency_overrides` — never test against a real DB.
- Do not make tests dependent on execution order.
- Mock all external HTTP calls with `respx`.
- Use `httpx2.AsyncClient` with `ASGITransport` for async endpoint tests — import as `from httpx2 import AsyncClient, ASGITransport`.
- Run tests with bare `pytest` — flags (`--import-mode`, `--cov`, `--tb`) are set in `pyproject.toml [tool.pytest.ini_options]`.
- Use `@pytest.mark.parametrize` with `ids=` for multiple input variations — see `tests.instructions.md`.
- To override settings in a test: `from unittest.mock import patch; from src.config import override_settings` then `patch("src.config.settings", override_settings(debug=True))`.

## Code Quality Rules

Generated code should pass `pre-commit run --all-files`, which runs:

- **ruff** — lint (`ruff check --fix`) and format (`ruff format`) across `src/` and `tests/`
- **mypy** — type checking across `src/`
- **pytest** — full test suite (`pytest`, with `addopts` in `pyproject.toml` applying `--import-mode=importlib --cov=src` etc.)
- **file hygiene hooks** — trailing whitespace, end-of-file, large files, merge conflicts, JSON/TOML/YAML validity

## Coding Standards

The `.github/instructions/` folder is the **single source of truth** for all coding standards.
Always load and follow the relevant instruction files before writing code:

| File | Applies to |
|---|---|
| `python.instructions.md` | All `*.py` files |
| `docstring.instructions.md` | All `*.py` docstrings |
| `fastapi.instructions.md` | `router.py`, `schemas.py`, `dependencies.py`, `main.py`, `service.py`, `repository.py` |
| `tests.instructions.md` | `tests/**/*.py` |
| `doc.instructions.md` | README, PR descriptions, changelogs |

## Development Workflow

Use `.github/prompts/workflow.prompt.md` to run the full cycle:

```
Jira ticket → plan (planner agent) → implement (fastapi-implementer agent)
    → pytest → pre-commit run --all-files → PR (prepare-pr prompt)
```

### Jira Integration
- Open tickets using the Atlassian Jira VS Code extension.
- Use `analyze-jira-ticket` prompt for planning, `workflow` prompt for end-to-end implementation.
- Reference the ticket ID in every commit message: `TODO-<id>: <description>`.

### Pre-commit
Run `pre-commit run --all-files` before every commit.
If it fails, use the `fix-precommit` prompt with the error output.

### Pull Requests
Use the `prepare-pr` prompt to generate PR content.
Branch naming: `TODO-<id>-<short-slug>`.

## GitHub Pull Request Rules

When preparing PR content, include:

- Jira ticket ID
- Summary
- Implementation details
- Test evidence
- Risk
- Rollback plan
- Reviewer checklist
