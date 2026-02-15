from fastapi import APIRouter

from .earthquake import endpoints as earthquake_endpoints



api_router = APIRouter()

api_router.include_router(
    earthquake_endpoints.router, prefix="/earthquake", tags=["Earthquake"],
)
