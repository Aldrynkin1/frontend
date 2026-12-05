from pydantic import BaseModel, Field
from typing import Optional

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    category_id: int 
    price: float
    image: Optional[str] = None

    model_config = {"from_attributes": True}


class ProductResponce(BaseModel):
    id: int
    name: str
    description: Optional[str]
    category_id: int
    price: float
    image: Optional[str]

    model_config = {"from_attributes": True}

# name: Mapped[str] = mapped_column(String(100), unique=True)
# description: Mapped[Optional[str]] = mapped_column(String(100), default=None)
# category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
# price: Mapped[float] = mapped_column(Float)
# image: Mapped[Optional[str]] = mapped_column(String(250))