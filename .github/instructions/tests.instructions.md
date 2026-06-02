---
applyTo: "tests/**/*.py"
---

# Test Instructions

## Required Dependencies

- `pytest` — core test framework.
- `pytest-asyncio` — async fixture and test support.
- `httpx` — HTTP client for `TestClient` and `AsyncClient`.

## Directory Structure

Mirror `src/` under `tests/`:

```
tests/
├── conftest.py          # Global fixtures and DB setup
└── todos/
    └── test_router.py   # Mirrors src/todos/router.py
```

## Naming Conventions

- Test files: `test_<module>.py`.
- Test functions: `test_<action>_<expected_outcome>` — e.g., `test_create_todo_returns_201`, `test_get_todo_not_found_returns_404`.

## AAA Pattern

Follow **Arrange → Act → Assert** with single blank-line separation:

```python
def test_create_todo_returns_201(client):
    # Arrange
    payload = {"title": "Buy milk", "priority": "low"}

    # Act
    response = client.post("/todos/", json=payload)

    # Assert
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
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from src.main import app
from src.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function", autouse=True)
def setup_database():
    """Create all tables before each test and drop them after."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session() -> Session:
    """Yield a session scoped to a single test."""
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()

@pytest.fixture
def client(db_session: Session) -> TestClient:
    """Return a TestClient wired to the isolated test database."""
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
```

## Async Tests

- Mark async test functions with `@pytest.mark.asyncio`.
- Use `AsyncClient` with `ASGITransport` (not the deprecated `app=` shorthand):

```python
import pytest
from httpx import AsyncClient, ASGITransport
from src.main import app

@pytest.mark.asyncio
async def test_async_endpoint_returns_200():
    # Arrange & Act
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/todos/")

    # Assert
    assert response.status_code == 200
    assert "data" in response.json()
```

## Shared Fixtures

- Put global resources (client, DB session, seed data) in `tests/conftest.py` — keep test files DRY.
- Add a module-level docstring to every `conftest.py` and Google-style docstrings to non-trivial fixtures.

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
from src.schemas.todo import TodoCreate

def test_todo_title_blank_raises_validation_error():
    with pytest.raises(Exception):
        TodoCreate(title="   ", priority="medium")
```

## Mocking External Services

- Never make real HTTP requests to external APIs (Stripe, AWS, SendGrid, etc.) in tests.
- Use `unittest.mock` or `respx` to mock external HTTP endpoints and force predictable responses.