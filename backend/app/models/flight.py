from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.db.mixins import (
    UUIDPrimaryKeyMixin,
    TimestampMixin
)

class FlightModel(
    UUIDPrimaryKeyMixin,
    TimestampMixin,
    Base,
):
    __tablename__ = "flights"

    flight_number: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        index=True,
    )

    airline: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    origin: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    destination: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
