"""Version 1 API router.

Aggregates all v1 domain routers. No endpoint definitions live here —
only router composition. To add a new domain, import its router and call
``v1_router.include_router``.
"""

from fastapi import APIRouter

from src.todos.router import router as todos_router

v1_router = APIRouter(prefix="/v1")
v1_router.include_router(todos_router)
