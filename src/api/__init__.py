from fastapi import APIRouter

from .earthquake import endpoints as earthquake_endpoints
from .channel import endpoints as channel_endpoints
from .custom_field import endpoints as custom_field_endpoints



api_router = APIRouter()

api_router.include_router(
    earthquake_endpoints.router, prefix="/earthquake", tags=["Earthquake"],
)
api_router.include_router(
    channel_endpoints.router, prefix="/channel", tags=["Channel"],
)

api_router.include_router(
    custom_field_endpoints.router, prefix="/custom_field", tags=["Custom Field"],
)
