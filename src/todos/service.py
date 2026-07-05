"""Business logic for the Todo domain."""

from sqlalchemy.ext.asyncio import AsyncSession

from src.todos import repository
from src.todos.exceptions import TodoNotFoundError
from src.todos.models import Todo


async def get_all_todos(db: AsyncSession) -> list[Todo]:
    """Return all todo items.

    Args:
        db: The async database session.

    Returns:
        A list of all Todo instances.
    """
    return await repository.get_all(db)


async def get_todo_by_id(db: AsyncSession, todo_id: int) -> Todo:
    """Return a single todo by its ID, raising TodoNotFound if absent.

    Args:
        db: The async database session.
        todo_id: Primary key of the requested todo.

    Returns:
        The matching Todo instance.

    Raises:
        TodoNotFound: If no todo with the given id exists (HTTP 404).
    """
    todo = await repository.get_by_id(db, todo_id)
    if todo is None:
        raise TodoNotFoundError(todo_id)
    return todo
