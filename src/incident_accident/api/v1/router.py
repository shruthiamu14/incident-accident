from fastapi import APIRouter

from incident_accident.api.v1.health import router as health_router
from incident_accident.modules.incident_accident.router import router as incident_router

api_router = APIRouter()
api_router.include_router(health_router, tags=["health"])
api_router.include_router(incident_router, prefix="/incident-accident", tags=["incident-accident"])
