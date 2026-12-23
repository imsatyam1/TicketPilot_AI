from sqlalchemy.ext.asyncio import AsyncSession

from app.models.flight_search import FlightSearchRecord
from app.schemas.flight import FlightSearchRequest


class FlightSearchRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def record(self, request: FlightSearchRequest) -> FlightSearchRecord:
        record = FlightSearchRecord(
            origin=request.origin,
            destination=request.destination,
            departure_date=request.departure_date.isoformat(),
        )
        self._session.add(record)
        await self._session.commit()
        await self._session.refresh(record)
        return record
