import pytest


@pytest.mark.api
async def test_health(client):
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["success"] is True


@pytest.mark.api
async def test_create_and_fetch_incident(client):
    create_response = await client.post(
        "/api/v1/incident-accident/create-incident-report-level-1/",
        json={
            "incident_no": "INC-001",
            "vehicle_number": "BUS-101",
            "fleet_type": "ELECTRIC",
            "location": "Depot Gate",
            "description": "Minor collision",
            "photo_urls": ["https://example.com/photo1.jpg"],
        },
    )
    assert create_response.status_code == 200

    records_response = await client.get("/api/v1/incident-accident/incident-records/")
    assert records_response.status_code == 200
    rows = records_response.json()["data"]
    assert len(rows) >= 1


@pytest.mark.api
async def test_excluded_routes_are_not_exposed(client):
    reinspection = await client.get("/api/v1/incident-accident/download-reinspection-photos/1/")
    master_route = await client.get("/api/v1/incident-accident/get-vehicles-by-fleet-type/")

    assert reinspection.status_code == 404
    assert master_route.status_code == 404
