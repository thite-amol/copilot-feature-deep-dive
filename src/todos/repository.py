"""Persistence layer for the Todo domain — all SQL/ORM queries live here."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.todos.models import Todo


async def get_all(db: AsyncSession) -> list[Todo]:
    """Fetch all todo items ordered by id ascending.

    Args:
        db: The async database session.

    Returns:
        A list of all Todo ORM instances.
    """
    result = await db.execute(select(Todo).order_by(Todo.id))
    return list(result.scalars().all())


async def get_by_id(db: AsyncSession, todo_id: int) -> Todo | None:
    """Fetch a single todo by its primary key.

    Args:
        db: The async database session.
        todo_id: Primary key of the todo to fetch.

    Returns:
        The matching Todo instance, or None if not found.
    """
    result = await db.execute(select(Todo).where(Todo.id == todo_id))
    return result.scalar_one_or_none()
