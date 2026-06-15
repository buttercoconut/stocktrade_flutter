"""Pydantic schemas for API payloads.
"""

from pydantic import BaseModel, Field
from typing import Optional

# User schemas
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True

# Account schemas
class AccountOut(BaseModel):
    id: int
    balance: float

    class Config:
        orm_mode = True

# Stock schemas
class StockOut(BaseModel):
    id: int
    symbol: str
    name: str
    price: float

    class Config:
        orm_mode = True

# Order schemas
class OrderCreate(BaseModel):
    stock_id: int
    quantity: int
    side: str  # "buy" or "sell"

class OrderOut(BaseModel):
    id: int
    stock_id: int
    quantity: int
    price: float
    side: str
    status: str

    class Config:
        orm_mode = True
