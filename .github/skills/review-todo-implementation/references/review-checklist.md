# Todo Implementation Review Checklist

A project-specific checklist for reviewing Todo CRUD feature implementations
against the architecture rules, domain rules, and quality standards defined in
`.github/copilot-instructions.md` and `.github/instructions/`.

---

## 1. Architecture Rules

- [ ] Route handlers are **thin** — no SQL, no business logic inline
- [ ] Business logic is in `src/todos/service.py`
- [ ] All SQL/ORM queries are in `src/todos/repository.py`
- [ ] Schemas are in `src/todos/schemas.py` — not inlined in the router
- [ ] Database models are in `src/todos/models.py`
- [ ] Domain exception (`TodoNotFound`) is in `src/todos/exceptions.py`
- [ ] Router uses `APIRouter(prefix="/v1/todos", tags=["todos"])`
- [ ] Router dependency injects `db: Session = Depends(get_db)`

---

## 2. Todo Domain Rules

### Required Fields

- [ ] `id` — integer primary key, auto-increment
- [ ] `title` — string, non-nullable
- [ ] `description` — string, nullable
- [ ] `is_completed` — boolean, default `False`
- [ ] `priority` — string, default `"medium"`
- [ ] `created_at` — datetime, set on insert
- [ ] `updated_at` — datetime, updated on every update

### Validation

- [ ] `title` is required — missing `title` returns 422
- [ ] Blank `title` (e.g. `""` or `"   "`) returns 422 — `min_length=1` is set
- [ ] `priority` only accepts `"low"`, `"medium"`, `"high"` — anything else returns 422
- [ ] `priority` defaults to `"medium"` when not provided
- [ ] `is_completed` defaults to `False` when not provided

---

## 3. HTTP Status Codes

| Endpoint | Success | Not Found |
|----------|---------|-----------|
| `POST /v1/todos` | 201 Created | — |
| `GET /v1/todos` | 200 OK | — |
| `GET /v1/todos/{id}` | 200 OK | 404 Not Found |
| `PUT /v1/todos/{id}` | 200 OK | 404 Not Found |
| `DELETE /v1/todos/{id}` | 204 No Content | 404 Not Found |

- [ ] POST returns **201**, not 200
- [ ] DELETE returns **204** with no body
- [ ] Missing ID returns `{"detail": "Todo not found"}` with **404**
- [ ] Invalid input returns **422** Unprocessable Entity

---

## 4. Pydantic Schema Rules

- [ ] `_TodoBase` (internal base class, prefixed with `_`) holds shared fields
- [ ] `TodoCreate` inherits from `_TodoBase` with all fields required/defaulted
- [ ] `TodoUpdate` allows all fields optional (for partial updates)
- [ ] `TodoResponse` has `model_config = ConfigDict(from_attributes=True, populate_by_name=True)`
- [ ] `TodoResponse` includes `id`, `created_at`, `updated_at`
- [ ] Each `Field(...)` has a `description` set (one concise sentence, max ~80 chars)
- [ ] No `Attributes:` section on Pydantic models — `Field(description=...)` is the single source of truth

---

## 5. Test Coverage

- [ ] `test_create_todo_returns_201` — happy path
- [ ] `test_create_todo_blank_title_returns_422` — validation
- [ ] `test_create_todo_missing_title_returns_422` — validation
- [ ] `test_create_todo_invalid_priority_returns_422` — validation
- [ ] `test_create_todo_priority_defaults_to_medium` — default value
- [ ] `test_get_todos_returns_200_empty_list` — empty state
- [ ] `test_get_todos_returns_200_with_items` — populated state
- [ ] `test_get_todo_returns_200` — happy path
- [ ] `test_get_todo_not_found_returns_404` — not found
- [ ] `test_update_todo_returns_200` — happy path
- [ ] `test_update_todo_not_found_returns_404` — not found
- [ ] `test_delete_todo_returns_204` — happy path
- [ ] `test_delete_todo_not_found_returns_404` — not found

### Test Quality

- [ ] All tests follow **Arrange → Act → Assert** (AAA) with blank-line separation
- [ ] Tests use an **isolated SQLite database** — never touch dev/prod DB
- [ ] `setup_database` fixture runs `create_all` / `drop_all` around each test
- [ ] `dependency_overrides[get_db]` is used to inject the test session
- [ ] Tests are **independent** — no test depends on another test's data
- [ ] Test names follow `test_<action>_<expected_outcome>` convention

---

## 6. Code Quality

- [ ] All public modules, classes, and functions have **Google-style docstrings**
- [ ] No linting errors: `ruff check src/ tests/`
- [ ] No formatting errors: `ruff format src/ tests/`
- [ ] No type errors: `mypy src/`
- [ ] All pre-commit hooks pass: `pre-commit run --all-files`
- [ ] No raw SQL strings — only SQLAlchemy ORM

---

## 7. FastAPI Conventions

- [ ] Explicit `response_model=` on every route
- [ ] `status_code=` explicitly set on every route
- [ ] No database/ORM logic in `router.py`
- [ ] Domain exception class `TodoNotFound(HTTPException)` defined in `exceptions.py` — not a bare `HTTPException` raised inline in the router
- [ ] `get_db` dependency is the only way sessions enter route handlers
- [ ] Every directory containing Python modules has an `__init__.py` file
- [ ] Router uses `APIRouter(prefix="/v1/todos", tags=["todos"])`
