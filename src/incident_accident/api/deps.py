from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from incident_accident.infrastructure.persistence.session import get_session_factory
from incident_accident.infrastructure.persistence.uow import UnitOfWork


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    session_factory = get_session_factory()
    async with session_factory() as session:
        yield session


def get_uow(session: AsyncSession) -> UnitOfWork:
    return UnitOfWork(session)
