from typing import Optional
from sqlalchemy import String, ForeignKey, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..core.database import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, unique=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[Optional[str]] = mapped_column(String(100), default=None)
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id", ondelete="CASCADE"))
    price: Mapped[float] = mapped_column(Float)
    image: Mapped[Optional[str]] = mapped_column(String(250))

    category: Mapped["Category"] = relationship("Category", back_populates="products")

    def __str__(self):
        return f"Product {self.name} with price {self.price}"
