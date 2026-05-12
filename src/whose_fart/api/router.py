from fastapi import APIRouter

from whose_fart.api import health

api_router = APIRouter()
api_router.include_router(health.router)
