"""Pydantic schemas for the Todo domain."""

from datetime import datetime

from pydantic import ConfigDict, Field

from src.schemas import CustomModel


class _TodoBase(CustomModel):
    """Internal base schema with shared Todo fields.

    Prefixed with ``_`` so it is excluded from the OpenAPI schema.
    """

    title: str = Field(
        description="Short title of the todo item.",
        min_length=1,
        max_length=255,
    )
    description: str | None = Field(
        default=None,
        description="Optional longer description of the todo.",
    )
    completed: bool = Field(
        default=False,
        description="Whether the todo item has been completed.",
    )


class TodoResponse(_TodoBase):
    """Response schema for a single todo item."""

    id: int = Field(description="Unique identifier of the todo.")
    created_at: datetime = Field(description="Timestamp when the todo was created.")
    updated_at: datetime = Field(description="Timestamp of the most recent update.")

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)
