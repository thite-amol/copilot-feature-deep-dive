"""Todo domain router.

Exposes GET /v1/todos and GET /v1/todos/{todo_id}.
Route handlers are thin — all logic is delegated to the service layer.
"""

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.todos import service
from src.todos.models import Todo
from src.todos.schemas import TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])

_DB = Annotated[AsyncSession, Depends(get_db)]


@router.get("", response_model=list[TodoResponse], status_code=200)
async def list_todos(db: _DB) -> list[Todo]:
    """Return all todo items.

    Args:
        db: Injected async database session.

    Returns:
        A list of Todo ORM instances ordered by id ascending;
        serialised to TodoResponse by FastAPI via response_model.
    """
    return await service.get_all_todos(db)


@router.get("/{todo_id}", response_model=TodoResponse, status_code=200)
async def get_todo(todo_id: int, db: _DB) -> Todo:
    """Return a single todo item by its primary key.

    Args:
        todo_id: The primary key of the requested todo.
        db: Injected async database session.

    Returns:
        The matching Todo ORM instance; serialised to TodoResponse by FastAPI.

    Raises:
        TodoNotFoundError: When no todo with the given id exists (HTTP 404).
    """
    return await service.get_todo_by_id(db, todo_id)
