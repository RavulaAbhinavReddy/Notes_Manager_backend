from fastapi import APIRouter

from app.api.v1.routes import note
from app.api.v1.routes import user


api_router = APIRouter()

api_router.include_router(
    note.router
)

api_router.include_router(
    user.router
)