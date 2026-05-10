# app/models/order.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class OrderBase(BaseModel):
    user_id: int
    stock_id: int
    quantity: int
    price: float
    side: str  # "buy" or "sell"

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int
    status: str = "pending"
    created_at: datetime

    class Config:
        orm_mode = True
