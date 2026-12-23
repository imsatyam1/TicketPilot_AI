from app.providers.interfaces import FlightProvider
from app.schemas.flight import FlightSearchRequest, FlightSearchResponse


class FlightSearchService:
    def __init__(self, provider: FlightProvider) -> None:
        self._provider = provider

    async def search(self, request: FlightSearchRequest) -> FlightSearchResponse:
        flights = await self._provider.search(request)
        return FlightSearchResponse(flights=flights)
