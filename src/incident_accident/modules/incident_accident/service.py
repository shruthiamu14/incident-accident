from __future__ import annotations

from datetime import date, datetime
from io import BytesIO

from openpyxl import Workbook

from incident_accident.core.exceptions import NotFoundError
from incident_accident.infrastructure.persistence.repositories.incident_repository import IncidentRepositorySQLA
from incident_accident.infrastructure.persistence.uow import UnitOfWork
from incident_accident.modules.incident_accident import schemas


class IncidentAccidentService:
    def __init__(self, repo: IncidentRepositorySQLA, uow: UnitOfWork) -> None:
        self.repo = repo
        self.uow = uow

    async def list_incidents(self):
        return await self.repo.list_incidents()

    async def incident_details(self, incident_id: int):
        entity = await self.repo.get_incident(incident_id)
        if entity is None:
            raise NotFoundError("Incident not found")
        return entity

    async def list_pending_level1(self):
        return await self.repo.list_pending_level1()

    async def create_incident_report_level1(self, payload: schemas.IncidentReportCreate):
        entity = await self.repo.create_incident(payload.model_dump(exclude_none=True))
        await self.uow.commit()
        return entity

    async def update_incident_report_level1(self, payload: schemas.IncidentReportPatch):
        incident_id = payload.id
        data = payload.model_dump(exclude_none=True)
        data.pop("id", None)
        entity = await self.repo.update_incident(incident_id, data)
        if entity is None:
            raise NotFoundError("Incident not found")
        await self.uow.commit()
        return entity

    async def create_or_update_first_party(self, payload: schemas.FirstPartyPayload):
        entity = await self.repo.upsert_first_party(payload.incident_id, payload.model_dump(exclude={"incident_id"}))
        await self.uow.commit()
        return entity

    async def create_or_update_third_party(self, payload: schemas.ThirdPartyPayload):
        entity = await self.repo.upsert_third_party(payload.incident_id, payload.model_dump(exclude={"incident_id"}))
        await self.uow.commit()
        return entity

    async def create_or_update_root_cause(self, payload: schemas.RootCausePayload):
        entity = await self.repo.upsert_root_cause(payload.incident_id, payload.model_dump(exclude={"incident_id"}))
        await self.uow.commit()
        return entity

    async def pending_first_party(self):
        return await self.repo.list_pending_first_party()

    async def pending_third_party(self):
        return await self.repo.list_pending_third_party()

    async def pending_root_cause(self):
        return await self.repo.list_pending_root_cause()

    async def action_undertaken(self, payload: schemas.ActionUndertakenPayload):
        entity = await self.repo.update_incident(
            payload.incident_id,
            {"action_undertaken": payload.action_undertaken, "level1_status": "completed"},
        )
        if entity is None:
            raise NotFoundError("Incident not found")
        await self.uow.commit()
        return entity

    async def approve(self, payload: schemas.ApprovePayload):
        entity = await self.repo.update_incident(
            payload.incident_id,
            {"approval_status": "approved", "approved_at": datetime.utcnow()},
        )
        if entity is None:
            raise NotFoundError("Incident not found")
        await self.uow.commit()
        return entity

    async def extend_time(self, payload: schemas.ExtendTimePayload):
        entity = await self.repo.update_incident(payload.incident_id, {"extended_due_date": payload.extended_due_date})
        if entity is None:
            raise NotFoundError("Incident not found")
        await self.uow.commit()
        return entity

    async def bulk_extend_time(self, payload: schemas.BulkExtendTimePayload):
        updated = []
        for item in payload.items:
            entity = await self.repo.update_incident(item.incident_id, {"extended_due_date": item.extended_due_date})
            if entity is not None:
                updated.append(entity.id)
        await self.uow.commit()
        return {"updated_incident_ids": updated}

    async def reassign(self, incident_id: int, payload: schemas.ReassignPayload):
        entity = await self.repo.update_incident(incident_id, {"assigned_to": payload.assigned_to})
        if entity is None:
            raise NotFoundError("Incident not found")
        await self.uow.commit()
        return entity

    async def approved_records(self, start_date_str: str, end_date_str: str):
        start_date = date.fromisoformat(start_date_str)
        end_date = date.fromisoformat(end_date_str)
        return await self.repo.get_approved_between(start_date, end_date)

    async def generate_document(self, incident_id: int):
        incident = await self.incident_details(incident_id)
        return (
            f"Incident Report\n"
            f"ID: {incident.id}\n"
            f"Incident No: {incident.incident_no or '-'}\n"
            f"Location: {incident.location or '-'}\n"
            f"Description: {incident.description or '-'}\n"
        )

    async def download_incident_photos(self, incident_id: int):
        incident = await self.incident_details(incident_id)
        return {"incident_id": incident.id, "photo_urls": incident.photo_urls}

    async def export_excel(self) -> bytes:
        records = await self.repo.list_incidents()

        wb = Workbook()
        ws = wb.active
        ws.title = "Incident Report"
        ws.append(["ID", "Incident No", "Date", "Vehicle", "Location", "Approval Status"])

        for record in records:
            ws.append(
                [
                    record.id,
                    record.incident_no,
                    record.incident_date.isoformat() if record.incident_date else "",
                    record.vehicle_number,
                    record.location,
                    record.approval_status,
                ]
            )

        out = BytesIO()
        wb.save(out)
        return out.getvalue()
