install:
	pip install -e .[dev]

dev:
	uvicorn incident_accident.main:app --reload --host 0.0.0.0 --port 8000

run:
	uvicorn incident_accident.main:app --host 0.0.0.0 --port 8000

migrate:
	alembic upgrade head

test:
	pytest -q
