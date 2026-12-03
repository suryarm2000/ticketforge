import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, Identity, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Event(Base):
    __tablename__ = "events"
    __table_args__ = (CheckConstraint("price > 0", name="price_positive"),)

    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    venue: Mapped[str] = mapped_column(String(200))
    date: Mapped[datetime.date]
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))


if __name__ == "__main__":
    from sqlalchemy.schema import CreateTable
    from database import engine

    print(CreateTable(Event.__table__).compile(engine))