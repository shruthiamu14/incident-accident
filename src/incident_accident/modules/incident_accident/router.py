from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse, StreamingResponse

from incident_accident.core.responses import ok
from incident_accident.modules.incident_accident.deps import get_incident_service
from incident_accident.modules.incident_accident.schemas import (
    ActionUndertakenPayload,
    ApprovePayload,
    BulkExtendTimePayload,
    ExtendTimePayload,
    FirstPartyPayload,
    IncidentReportCreate,
    IncidentReportPatch,
    ReassignPayload,
    RootCausePayload,
    ThirdPartyPayload,
)
from incident_accident.modules.incident_accident.service import IncidentAccidentService

router = APIRouter()


@router.get("/incident-records/")
async def incident_records(service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.list_incidents()
    return ok(data=[_serialize_incident(row) for row in data])


@router.get("/incident-details/{id}")
async def incident_details(id: int, service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.incident_details(id)
    return ok(data=_serialize_incident(data))


@router.get("/get-incident-pending-records-level-1/")
async def pending_level1(service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.list_pending_level1()
    return ok(data=[_serialize_incident(row) for row in data])


@router.post("/create-incident-report-level-1/")
async def create_incident_report_level1(
    payload: IncidentReportCreate,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_incident_report_level1(payload)
    return ok(data=_serialize_incident(data), message="Incident created")


@router.patch("/update-incident-report-level-1/")
async def update_incident_report_level1(
    payload: IncidentReportPatch,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.update_incident_report_level1(payload)
    return ok(data=_serialize_incident(data), message="Incident updated")


@router.post("/create-first-party-details/")
async def create_first_party_details(
    payload: FirstPartyPayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_first_party(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="First-party details saved")


@router.post("/create-third-party-details/")
async def create_third_party_details(
    payload: ThirdPartyPayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_third_party(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="Third-party details saved")


@router.post("/create-root-cause/")
async def create_root_cause(
    payload: RootCausePayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_root_cause(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="Root cause saved")


@router.get("/get-first-party-incident-pending-records/")
async def get_first_party_pending(service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.pending_first_party()
    return ok(data=[_serialize_incident(row) for row in data])


@router.get("/get-third-party-incident-pending-records/")
async def get_third_party_pending(service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.pending_third_party()
    return ok(data=[_serialize_incident(row) for row in data])


@router.get("/get-root-cause-pending-records/")
async def get_root_cause_pending(service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.pending_root_cause()
    return ok(data=[_serialize_incident(row) for row in data])


@router.patch("/update-first-party-details/")
async def update_first_party_details(
    payload: FirstPartyPayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_first_party(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="First-party details updated")


@router.patch("/update-third-party-details/")
async def update_third_party_details(
    payload: ThirdPartyPayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_third_party(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="Third-party details updated")


@router.patch("/update-root-cause/")
async def update_root_cause(
    payload: RootCausePayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.create_or_update_root_cause(payload)
    return ok(data={"id": data.id, "incident_id": data.incident_id}, message="Root cause updated")


@router.api_route("/create-action-undertaken/", methods=["POST", "PATCH"])
async def create_action_undertaken(
    payload: ActionUndertakenPayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.action_undertaken(payload)
    return ok(data=_serialize_incident(data), message="Action undertaken updated")


@router.post("/approve/")
async def approve(payload: ApprovePayload, service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.approve(payload)
    return ok(data=_serialize_incident(data), message="Incident approved")


@router.post("/extend-time/")
async def extend_time(payload: ExtendTimePayload, service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.extend_time(payload)
    return ok(data=_serialize_incident(data), message="Incident timeline extended")


@router.post("/bulk-extend-time/")
async def bulk_extend_time(
    payload: BulkExtendTimePayload,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.bulk_extend_time(payload)
    return ok(data=data, message="Incidents timeline extended")


@router.post("/reassign/{id}")
async def reassign(id: int, payload: ReassignPayload, service: IncidentAccidentService = Depends(get_incident_service)):
    data = await service.reassign(id, payload)
    return ok(data=_serialize_incident(data), message="Incident reassigned")


@router.get("/get-approved-records/{start_date_str}/{end_date_str}")
async def get_approved_records(
    start_date_str: str,
    end_date_str: str,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.approved_records(start_date_str, end_date_str)
    return ok(data=[_serialize_incident(row) for row in data])


@router.get("/generate-document/{incident_id}/")
async def generate_document(incident_id: int, service: IncidentAccidentService = Depends(get_incident_service)):
    content = await service.generate_document(incident_id)
    return PlainTextResponse(content=content)


@router.get("/download-incident-photos/{incident_id}/")
async def download_incident_photos(
    incident_id: int,
    service: IncidentAccidentService = Depends(get_incident_service),
):
    data = await service.download_incident_photos(incident_id)
    return ok(data=data)


@router.get("/incident-report/export-excel/")
async def export_incident_excel(service: IncidentAccidentService = Depends(get_incident_service)):
    excel_bytes = await service.export_excel()
    headers = {"Content-Disposition": "attachment; filename=incident_report.xlsx"}
    return StreamingResponse(
        iter([excel_bytes]),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers=headers,
    )


def _serialize_incident(row) -> dict:
    return {
        "id": row.id,
        "incident_no": row.incident_no,
        "schedule_id": row.schedule_id,
        "vehicle_number": row.vehicle_number,
        "fleet_type": row.fleet_type,
        "incident_date": row.incident_date.isoformat() if row.incident_date else None,
        "location": row.location,
        "description": row.description,
        "level1_status": row.level1_status,
        "approval_status": row.approval_status,
        "action_undertaken": row.action_undertaken,
        "assigned_to": row.assigned_to,
        "extended_due_date": row.extended_due_date.isoformat() if row.extended_due_date else None,
        "photo_urls": row.photo_urls,
    }
