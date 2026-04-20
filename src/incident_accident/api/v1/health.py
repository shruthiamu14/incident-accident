from fastapi import APIRouter

from incident_accident.core.responses import ok

router = APIRouter()


@router.get("/health")
async def health_check() -> dict:
    return ok({"status": "healthy"})
