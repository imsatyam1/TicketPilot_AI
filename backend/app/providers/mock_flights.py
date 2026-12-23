from decimal import Decimal

from app.schemas.flight import FlightOption, FlightSearchRequest


class MockFlightProvider:
    async def search(self, request: FlightSearchRequest) -> list[FlightOption]:
        return [
            FlightOption(
                provider_id="mock-001",
                origin=request.origin,
                destination=request.destination,
                departure_date=request.departure_date,
                price=Decimal("349.00"),
                currency="USD",
            ),
            FlightOption(
                provider_id="mock-002",
                origin=request.origin,
                destination=request.destination,
                departure_date=request.departure_date,
                price=Decimal("417.50"),
                currency="USD",
            ),
        ]
