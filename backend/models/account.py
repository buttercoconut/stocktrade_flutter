"""Account model and Pydantic schemas.
"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from .database import Base

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    account_number = Column(String, unique=True, index=True, nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="accounts")
    orders = relationship("Order", back_populates="account")

# Pydantic schemas
from pydantic import BaseModel

class AccountBase(BaseModel):
    account_number: str

class AccountCreate(AccountBase):
    owner_id: int

class AccountRead(AccountBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True
