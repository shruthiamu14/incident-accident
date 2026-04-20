# IncidentAccident

FastAPI service for incident-accident APIs, structured to match siteops-platform.

## Scope
- Implements incident workflow APIs only.
- Does not implement auth APIs locally.
- Does not implement master fleet/schedule APIs locally.
- Does not include insurance or maintenance APIs.

## Deployed Dependencies
- Auth APIs are external/deployed and should be called directly by clients.
- Master APIs are external/deployed and should be called directly by clients.

## Run
1. Copy `.env.example` to `.env` and adjust values.
2. `make install`
3. `make migrate`
4. `make dev`
