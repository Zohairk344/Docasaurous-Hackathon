from fastapi import APIRouter

from backend.src.api.v1 import users, chapters, rag

api_router = APIRouter()
api_router.include_router(users.router, prefix="/v1")
api_router.include_router(chapters.router, prefix="/v1")
api_router.include_router(rag.router, prefix="/v1")
