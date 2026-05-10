# app/models/account.py
from pydantic import BaseModel
from typing import Optional

class AccountBase(BaseModel):
    user_id: int
    balance: float = 0.0

class Account(AccountBase):
    id: int
    is_active: bool = True

    class Config:
        orm_mode = True
