---
applyTo: "tests/**/*.py"
---

# Test Instructions

## Required Dependencies

- `pytest` — core test framework.
- `pytest-asyncio` — async fixture and test support.
- `httpx2` — HTTP client for `AsyncClient` and `ASGITransport` (Pydantic-maintained fork of `httpx`, drop-in replacement).

## Directory Structure

Mirror `src/` under `tests/`:

```
tests/
├── conftest.py              # Global fixtures and DB setup
└── {domain}/
    └── test_router.py       # Mirrors src/{domain}/router.py
```

## Naming Conventions

- Test files: `test_<module>.py`.
- Test functions: `test_<action>_<expected_outcome>` — e.g., `test_create_movie_returns_201`, `test_get_movie_not_found_returns_404`.

## AAA Pattern

Follow **Arrange → Act → Assert** with single blank-line separation:

```python
def test_create_movie_returns_201(client):
    payload = {"title": "Inception", "tmdb_id": 27205}

    response = client.post("/v1/movies", json=payload)

    assert response.status_code == 201
    assert response.json()["title"] == payload["title"]
```

## Database Isolation

- **Never** test against a production or development database.
- Use an isolated in-memory or file-based SQLite database for tests.
- Override the FastAPI `get_db` dependency via `app.dependency_overrides`.
- Use `yield` fixtures to set up and tear down state:

```python
# tests/conftest.py
import pytest
import pytest_asyncio
from httpx2 import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from src.main import app
from src.database import Base, get_db

DATABASE_URL = "sqlite+aiosqlite:///:memory:"

@pytest_asyncio.fixture(scope="function")
async def db_session() -> AsyncSession:
    """Yield an async session backed by an in-memory SQLite database."""
    engine = create_async_engine(DATABASE_URL, connect_args={"check_same_thread": False})
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    async with factory() as session:
        yield session
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()

@pytest_asyncio.fixture
async def client(db_session: AsyncSession) -> AsyncClient:
    """Return an AsyncClient wired to the isolated test database."""
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()
```

## Async Tests

- Mark async test functions with `@pytest.mark.asyncio`.
- Use `AsyncClient` with `ASGITransport` (not the deprecated `app=` shorthand):

```python
import pytest
from httpx2 import AsyncClient, ASGITransport
from src.main import app

@pytest.mark.asyncio
async def test_async_endpoint_returns_200():
    # Arrange & Act
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/v1/health")

    # Assert
    assert response.status_code == 200
    assert "status" in response.json()
```

## Shared Fixtures

- Put global resources (client, DB session, seed data) in `tests/conftest.py` — keep test files DRY.
- Add a module-level docstring to every `conftest.py` and Google-style docstrings to non-trivial fixtures.

## Parametrized Tests

Use `@pytest.mark.parametrize` to test multiple inputs without duplicating test functions.

### Basic pattern

```python
@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("title", "expected_status"),
    [
        ("Valid title", 201),
        ("", 422),
        ("   ", 422),
        ("x" * 256, 422),
    ],
    ids=["valid", "empty_string", "whitespace_only", "too_long"],
)
async def test_create_todo_title_validation(
    client: AsyncClient,
    title: str,
    expected_status: int,
) -> None:
    """Title field validation returns the correct HTTP status for each input."""
    response = await client.post("/v1/todos", json={"title": title})

    assert response.status_code == expected_status
```

### Rules

- **Always supply `ids=`** — makes output readable: `test_create[valid]` instead of `test_create[0]`.
- **Decorator order**: `@pytest.mark.asyncio` must be the outer decorator; `@pytest.mark.parametrize` is inner.
- **Extract large tables** into a module-level constant to keep the test function clean:

```python
_INVALID_TITLES = [
    ("", "empty_string"),
    ("   ", "whitespace_only"),
    ("x" * 256, "too_long"),
]

@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("title", "case_id"),
    _INVALID_TITLES,
    ids=[c[1] for c in _INVALID_TITLES],
)
async def test_create_todo_invalid_title_returns_422(
    client: AsyncClient, title: str, case_id: str
) -> None:
    """Invalid title values return 422 Unprocessable Entity."""
    response = await client.post("/v1/todos", json={"title": title})

    assert response.status_code == 422
```

- **`asyncio_mode = "auto"`** (set in `pyproject.toml`) means `@pytest.mark.asyncio` is optional for async functions — but keep it for parametrized async tests to make intent explicit.
- Combine parametrize with the `client` fixture as normal — pytest injects fixtures alongside parameters.

## Test Coverage

- Test the full HTTP pipeline (middleware → auth → route → response), not just service methods.
- Include both **happy paths** (200/201) and **unhappy paths** (400, 401, 403, 404, 422).
- Validate error responses by checking both the **status code** and the **response body shape**.
- Cover auth edge cases: missing token, malformed token, expired token, wrong token.
- Keep tests independent — do not rely on execution order.

## Pydantic Schema Unit Tests

- Test Pydantic schema validation logic directly on the model class — do not spin up the HTTP client just to test a field validator:

```python
import pytest
from src.movie.schemas import MovieCreate

def test_movie_title_blank_raises_validation_error():
    with pytest.raises(Exception):
        MovieCreate(title="   ", tmdb_id=27205)
```

## Mocking External Services

- Never make real HTTP requests to external APIs (Stripe, AWS, SendGrid, etc.) in tests.
- Use `unittest.mock` or `respx` to mock external HTTP endpoints and force predictable responses.
