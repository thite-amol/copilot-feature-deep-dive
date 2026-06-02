# Copilot Instructions for FastAPI Todo CRUD Demo

You are assisting with a FastAPI + SQLite Todo CRUD application.

## Project Goals

- Build a clean FastAPI backend for Todo CRUD operations.
- Use SQLite for local persistence.
- Use Pydantic for request and response validation.
- Use pytest for automated tests.
- Use pre-commit tools for code quality.
- Generate clean, reviewable GitHub pull requests linked to Jira tickets.

## Architecture Rules

- Keep route handlers thin.
- Organize code by domain under `src/todos/` (not by file type).
- Put API routes in `src/todos/router.py`.
- Put Pydantic schemas in `src/todos/schemas.py`.
- Put database models in `src/todos/models.py`.
- Put database/session setup in `src/database.py`.
- Put business logic in `src/todos/service.py`.
- Put persistence logic in `src/todos/repository.py`.
- Put tests under `tests/todos/`.
- `src/main.py` is the FastAPI app entry point.

## FastAPI Rules

- Use `APIRouter` with a version prefix: `APIRouter(prefix="/v1/todos", tags=["todos"])`.
- Use explicit response models on every route (`response_model=`).
- Use explicit status codes on every route (`status_code=`).
- Define domain-specific exception classes in `src/todos/exceptions.py` extending `HTTPException` — do not raise bare `HTTPException` inline in route handlers.
- Validate input using Pydantic with `Field` constraints (`min_length`, etc.).
- Do not put SQL/database logic directly in route handlers.
- Every directory containing Python modules must have an `__init__.py` file.
- Prefix internal Pydantic base classes with `_` so they don't appear in OpenAPI schemas.

## Todo Domain Rules

Todo fields:

- id
- title
- description
- is_completed
- priority
- created_at
- updated_at

Allowed priority values:

- low
- medium
- high

Validation:

- title is required.
- title must not be blank.
- priority defaults to medium.
- is_completed defaults to false.

## Testing Rules

- Use pytest.
- Add tests for success and failure scenarios.
- Use isolated SQLite database for tests.
- Do not make tests dependent on execution order.

## Code Quality Rules

Generated code should pass:

- ruff (lint + format — replaces black and isort)
- mypy
- pytest
- pre-commit (`pre-commit run --all-files`)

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
- Use `analyze-jira-ticket` prompt for planning, `implement-todo-ticket` prompt for implementation.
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
