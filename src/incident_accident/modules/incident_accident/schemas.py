from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field


class IncidentReportCreate(BaseModel):
    incident_no: str | None = None
    schedule_id: int | None = None
    vehicle_number: str | None = None
    fleet_type: str | None = None
    incident_date: date | None = None
    location: str | None = None
    description: str | None = None
    photo_urls: list[str] = Field(default_factory=list)


class IncidentReportPatch(BaseModel):
    id: int
    incident_no: str | None = None
    schedule_id: int | None = None
    vehicle_number: str | None = None
    fleet_type: str | None = None
    incident_date: date | None = None
    location: str | None = None
    description: str | None = None
    photo_urls: list[str] | None = None


class FirstPartyPayload(BaseModel):
    incident_id: int
    details: str | None = None
    injured_count: int = 0


class ThirdPartyPayload(BaseModel):
    incident_id: int
    details: str | None = None
    injured_count: int = 0


class RootCausePayload(BaseModel):
    incident_id: int
    cause: str | None = None
    remarks: str | None = None


class ActionUndertakenPayload(BaseModel):
    incident_id: int
    action_undertaken: str


class ApprovePayload(BaseModel):
    incident_id: int


class ExtendTimePayload(BaseModel):
    incident_id: int
    extended_due_date: date


class BulkExtendTimeItem(BaseModel):
    incident_id: int
    extended_due_date: date


class BulkExtendTimePayload(BaseModel):
    items: list[BulkExtendTimeItem]


class ReassignPayload(BaseModel):
    assigned_to: str
