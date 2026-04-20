from __future__ import annotations

from datetime import date

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from incident_accident.infrastructure.persistence.models.incident import (
    FirstPartyDetail,
    IncidentReport,
    RootCause,
    ThirdPartyDetail,
)


class IncidentRepositorySQLA:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_incidents(self) -> list[IncidentReport]:
        result = await self.session.execute(select(IncidentReport).order_by(IncidentReport.id.desc()))
        return list(result.scalars().all())

    async def list_pending_level1(self) -> list[IncidentReport]:
        result = await self.session.execute(
            select(IncidentReport).where(IncidentReport.level1_status == "pending").order_by(IncidentReport.id.desc())
        )
        return list(result.scalars().all())

    async def get_incident(self, incident_id: int) -> IncidentReport | None:
        result = await self.session.execute(select(IncidentReport).where(IncidentReport.id == incident_id))
        return result.scalar_one_or_none()

    async def create_incident(self, payload: dict) -> IncidentReport:
        entity = IncidentReport(**payload)
        self.session.add(entity)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def update_incident(self, incident_id: int, payload: dict) -> IncidentReport | None:
        incident = await self.get_incident(incident_id)
        if incident is None:
            return None
        for key, value in payload.items():
            setattr(incident, key, value)
        await self.session.flush()
        await self.session.refresh(incident)
        return incident

    async def upsert_first_party(self, incident_id: int, payload: dict) -> FirstPartyDetail:
        result = await self.session.execute(
            select(FirstPartyDetail).where(FirstPartyDetail.incident_id == incident_id)
        )
        entity = result.scalar_one_or_none()
        if entity is None:
            entity = FirstPartyDetail(incident_id=incident_id, **payload)
            self.session.add(entity)
        else:
            for key, value in payload.items():
                setattr(entity, key, value)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def upsert_third_party(self, incident_id: int, payload: dict) -> ThirdPartyDetail:
        result = await self.session.execute(
            select(ThirdPartyDetail).where(ThirdPartyDetail.incident_id == incident_id)
        )
        entity = result.scalar_one_or_none()
        if entity is None:
            entity = ThirdPartyDetail(incident_id=incident_id, **payload)
            self.session.add(entity)
        else:
            for key, value in payload.items():
                setattr(entity, key, value)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def upsert_root_cause(self, incident_id: int, payload: dict) -> RootCause:
        result = await self.session.execute(select(RootCause).where(RootCause.incident_id == incident_id))
        entity = result.scalar_one_or_none()
        if entity is None:
            entity = RootCause(incident_id=incident_id, **payload)
            self.session.add(entity)
        else:
            for key, value in payload.items():
                setattr(entity, key, value)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def list_pending_first_party(self) -> list[IncidentReport]:
        result = await self.session.execute(
            select(IncidentReport)
            .outerjoin(FirstPartyDetail, FirstPartyDetail.incident_id == IncidentReport.id)
            .where(FirstPartyDetail.id.is_(None))
            .order_by(IncidentReport.id.desc())
        )
        return list(result.scalars().all())

    async def list_pending_third_party(self) -> list[IncidentReport]:
        result = await self.session.execute(
            select(IncidentReport)
            .outerjoin(ThirdPartyDetail, ThirdPartyDetail.incident_id == IncidentReport.id)
            .where(ThirdPartyDetail.id.is_(None))
            .order_by(IncidentReport.id.desc())
        )
        return list(result.scalars().all())

    async def list_pending_root_cause(self) -> list[IncidentReport]:
        result = await self.session.execute(
            select(IncidentReport)
            .outerjoin(RootCause, RootCause.incident_id == IncidentReport.id)
            .where(RootCause.id.is_(None))
            .order_by(IncidentReport.id.desc())
        )
        return list(result.scalars().all())

    async def get_approved_between(self, start_date: date, end_date: date) -> list[IncidentReport]:
        result = await self.session.execute(
            select(IncidentReport)
            .where(
                and_(
                    IncidentReport.approval_status == "approved",
                    IncidentReport.incident_date >= start_date,
                    IncidentReport.incident_date <= end_date,
                )
            )
            .order_by(IncidentReport.id.desc())
        )
        return list(result.scalars().all())
