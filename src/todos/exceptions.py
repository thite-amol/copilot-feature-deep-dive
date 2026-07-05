"""Domain-specific exceptions for the Todo domain."""

from src.exceptions import AppError


class TodoNotFoundError(AppError):
    """Raised when a requested todo item does not exist."""

    def __init__(self, todo_id: int) -> None:
        super().__init__(status_code=404, detail=f"Todo with id={todo_id} was not found.")
