from typing import Protocol

from app.schemas.flight import FlightOption, FlightSearchRequest


class FlightProvider(Protocol):
    async def search(self, request: FlightSearchRequest) -> list[FlightOption]: ...
