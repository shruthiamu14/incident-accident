import os
from pathlib import Path

import pytest_asyncio
from httpx import ASGITransport, AsyncClient

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./incident_accident_test.db"
os.environ["DATABASE_URL_SYNC"] = "sqlite:///./incident_accident_test.db"
os.environ["APP_ENV"] = "test"

from incident_accident.core.config import get_settings
from incident_accident.infrastructure.persistence.base import Base
from incident_accident.infrastructure.persistence.session import get_engine, get_session_factory
from incident_accident.main import create_app


@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_database():
    get_settings.cache_clear()
    get_engine.cache_clear()
    get_session_factory.cache_clear()

    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()

    test_db = Path("incident_accident_test.db")
    if test_db.exists():
        test_db.unlink()


@pytest_asyncio.fixture
async def client() -> AsyncClient:
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
