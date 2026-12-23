from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class FlightSearchRequest(BaseModel):
    origin: str = Field(min_length=3, max_length=3, examples=["SFO"])
    destination: str = Field(min_length=3, max_length=3, examples=["JFK"])
    departure_date: date

    @field_validator("origin", "destination", mode="before")
    @classmethod
    def normalize_airport_code(cls, value: str) -> str:
        return value.strip().upper()


class FlightOption(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    provider_id: str
    origin: str
    destination: str
    departure_date: date
    price: Decimal
    currency: str = "USD"


class FlightSearchResponse(BaseModel):
    flights: list[FlightOption]
