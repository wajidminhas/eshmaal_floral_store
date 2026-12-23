from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class Flower(Base):
    __tablename__ = "flowers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    stock_count: Mapped[int] = mapped_column(default=0, nullable=False)