"""Tests for the Todo domain endpoints.

Covers:
- GET /v1/todos  — list all todos (empty and populated states)
- GET /v1/todos/{todo_id} — retrieve a single todo (happy path and 404)
"""

import pytest
from httpx2 import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from src.todos.models import Todo

# ── helpers ───────────────────────────────────────────────────────────────────


async def _create_todo(
    db: AsyncSession,
    title: str,
    description: str | None = None,
    completed: bool = False,
) -> Todo:
    """Insert a Todo row and return the committed, refreshed instance."""
    todo = Todo(title=title, description=description, completed=completed)
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo


# ── GET /v1/todos ─────────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_list_todos_empty_returns_200(client: AsyncClient) -> None:
    """GET /v1/todos returns 200 with an empty list when no todos exist."""
    # Act
    response = await client.get("/v1/todos")

    # Assert
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_list_todos_returns_all_items(client: AsyncClient, db_session: AsyncSession) -> None:
    """GET /v1/todos returns every seeded todo."""
    # Arrange
    await _create_todo(db_session, "Buy milk")
    await _create_todo(db_session, "Write tests")

    # Act
    response = await client.get("/v1/todos")

    # Assert
    assert response.status_code == 200
    titles = [item["title"] for item in response.json()]
    assert "Buy milk" in titles
    assert "Write tests" in titles


@pytest.mark.asyncio
async def test_list_todos_response_schema(client: AsyncClient, db_session: AsyncSession) -> None:
    """GET /v1/todos items contain all required fields."""
    # Arrange
    await _create_todo(db_session, "Schema check", description="Verify all fields")

    # Act
    response = await client.get("/v1/todos")

    # Assert
    item = response.json()[0]
    assert "id" in item
    assert "title" in item
    assert "description" in item
    assert "completed" in item
    assert "created_at" in item
    assert "updated_at" in item


# ── GET /v1/todos/{todo_id} ───────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_get_todo_returns_200(client: AsyncClient, db_session: AsyncSession) -> None:
    """GET /v1/todos/{id} returns the correct todo."""
    # Arrange
    todo = await _create_todo(db_session, "Fetch by ID")

    # Act
    response = await client.get(f"/v1/todos/{todo.id}")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == todo.id
    assert body["title"] == "Fetch by ID"
    assert body["completed"] is False


@pytest.mark.asyncio
async def test_get_todo_not_found_returns_404(client: AsyncClient) -> None:
    """GET /v1/todos/{id} returns 404 when the todo does not exist."""
    # Act
    response = await client.get("/v1/todos/99999")

    # Assert
    assert response.status_code == 404
    assert "detail" in response.json()
