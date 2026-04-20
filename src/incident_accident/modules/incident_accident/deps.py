from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from incident_accident.api.deps import get_session
from incident_accident.infrastructure.persistence.repositories.incident_repository import IncidentRepositorySQLA
from incident_accident.infrastructure.persistence.uow import UnitOfWork
from incident_accident.modules.incident_accident.service import IncidentAccidentService


async def get_incident_service(session: AsyncSession = Depends(get_session)) -> IncidentAccidentService:
    return IncidentAccidentService(repo=IncidentRepositorySQLA(session), uow=UnitOfWork(session))
