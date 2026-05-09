"""Order model and Pydantic schemas.
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Float, Enum
from sqlalchemy.orm import relationship

from .database import Base

class OrderStatus(str, Enum):
    PENDING = "pending"
    FILLED = "filled"
    CANCELLED = "cancelled"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    stock_id = Column(Integer, ForeignKey("stocks.id"))
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(Enum(OrderStatus), default=OrderStatus.PENDING)

    account = relationship("Account", back_populates="orders")
    stock = relationship("Stock")

# Pydantic schemas
from pydantic import BaseModel

class OrderBase(BaseModel):
    account_id: int
    stock_id: int
    quantity: int
    price: float

class OrderCreate(OrderBase):
    pass

class OrderRead(OrderBase):
    id: int
    status: OrderStatus

    class Config:
        orm_mode = True
