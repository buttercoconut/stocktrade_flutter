"""Stock model and Pydantic schemas.
"""

from sqlalchemy import Column, Integer, String

from .database import Base

class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)

# Pydantic schemas
from pydantic import BaseModel

class StockBase(BaseModel):
    symbol: str
    name: str

class StockRead(StockBase):
    id: int

    class Config:
        orm_mode = True
