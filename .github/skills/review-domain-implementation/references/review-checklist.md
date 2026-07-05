# Domain Implementation Review Checklist

A project-agnostic checklist for reviewing FastAPI domain feature implementations
against the architecture rules and quality standards defined in
`.github/copilot-instructions.md` and `.github/instructions/`.

---

## 1. Architecture Rules

- [ ] Route handlers are **thin** — no SQL, no business logic inline
- [ ] Business logic is in `src/{domain}/service.py`
- [ ] All SQL/ORM queries are in `src/{domain}/repository.py`
- [ ] Schemas are in `src/{domain}/schemas.py` — not inlined in the router
- [ ] SQLAlchemy models are in `src/{domain}/models.py`
- [ ] Domain exceptions are in `src/{domain}/exceptions.py` extending `AppError`
- [ ] Router uses `APIRouter(prefix="/v1/{domain}", tags=["{domain}"])`
- [ ] Domain router is registered in `src/api/v1/router.py`
- [ ] Route dependency injects `db: AsyncSession = Depends(get_db)`

---

## 2. Domain Model Rules

- [ ] All required domain fields are present with correct SQLAlchemy types
- [ ] `created_at` is set on insert (`server_default=func.now()`)
- [ ] `updated_at` is updated on every write (`onupdate=func.now()`)
- [ ] Non-nullable fields have appropriate constraints
- [ ] Foreign key relationships have correct `ForeignKey()` declarations

---

## 3. Schema & Validation Rules

- [ ] Internal base classes are prefixed with `_`
- [ ] All required `Field` constraints are applied (`min_length`, `ge`, `pattern`, etc.)
- [ ] Response schemas use `model_config = ConfigDict(from_attributes=True)`
- [ ] `Field(description=...)` is used as the single source of truth for field docs
- [ ] No `Attributes:` section in Pydantic model docstrings

---

## 4. HTTP Status Codes

| Operation | Success | Not Found | Validation Error |
|-----------|---------|-----------|------------------|
| `POST` create | **201** Created | — | 422 |
| `GET` list | **200** OK | — | — |
| `GET` single | **200** OK | **404** Not Found | — |
| `PUT`/`PATCH` update | **200** OK | **404** Not Found | 422 |
| `DELETE` | **204** No Content | **404** Not Found | — |

- [ ] POST returns **201**, not 200
- [ ] DELETE returns **204** with no body
- [ ] Missing resource returns a domain exception with **404**
- [ ] Invalid input returns **422** Unprocessable Entity

---

## 5. Error Handling

- [ ] Domain exceptions extend `AppError(HTTPException)` from `src/exceptions.py`
- [ ] No bare `raise HTTPException(...)` inline in route handlers
- [ ] No internal paths, stack traces, or raw exception messages in HTTP responses

---

## 6. Test Coverage

- [ ] Happy path (2xx) test exists for each endpoint
- [ ] Unhappy path (4xx) test exists for each endpoint
- [ ] 422 validation tests cover required fields and constraint violations
- [ ] Tests use isolated async in-memory SQLite database
- [ ] Tests follow AAA (Arrange → Act → Assert) structure
- [ ] No test depends on execution order
- [ ] External HTTP calls are mocked with `respx`

---

## 7. Code Quality

- [ ] Google-style docstrings on all public modules, classes, and functions
- [ ] No `print()` statements in production code
- [ ] No broad `except Exception:` without justification
- [ ] `ruff` and `mypy` pass without suppressions
- [ ] `pre-commit run --all-files` passes cleanly
