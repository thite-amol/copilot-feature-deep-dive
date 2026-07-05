"""Shared Pydantic base model and global response schemas."""

from pydantic import BaseModel, ConfigDict


class CustomModel(BaseModel):
    """Base model with consistent serialization settings.

    All project Pydantic schemas should inherit from this model to ensure
    uniform field-name handling and serialization behaviour across the project.
    """

    model_config = ConfigDict(populate_by_name=True)


class HealthResponse(CustomModel):
    """Response body returned by the health endpoint."""

    status: str
