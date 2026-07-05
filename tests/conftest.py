"""Global pytest fixtures shared across the entire test suite.

Provides:
- ``db_session``: an isolated in-memory SQLite async session, recreated per test.
- ``client``: an AsyncClient wired to the FastAPI app with the test DB injected.
"""

import pytest_asyncio
from httpx2 import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.database import Base, get_db
from src.main import app

_TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest_asyncio.fixture(scope="function")
async def db_session() -> AsyncSession:
    """Yield an async session backed by an isolated in-memory SQLite database.

    Creates all ORM tables before the test and drops them afterwards to
    guarantee full isolation — no state leaks between test functions.

    Yields:
        An AsyncSession connected to a fresh in-memory SQLite database.
    """
    engine = create_async_engine(
        _TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
    )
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
    """Return an AsyncClient wired to the isolated test database.

    Overrides the ``get_db`` dependency to inject the test session so no
    test ever touches the application database. All overrides are cleared
    after the test.

    Args:
        db_session: The test-scoped database session fixture.

    Yields:
        An AsyncClient configured to call the FastAPI application.
    """

    async def _override_get_db() -> AsyncSession:
        yield db_session

    app.dependency_overrides[get_db] = _override_get_db
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as ac:
        yield ac
    app.dependency_overrides.clear()
