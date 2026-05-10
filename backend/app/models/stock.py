# app/models/stock.py
from pydantic import BaseModel
from typing import Optional

class StockBase(BaseModel):
    symbol: str
    name: str
    price: float

class Stock(StockBase):
    id: int

    class Config:
        orm_mode = True
