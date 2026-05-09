"""Account API router.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.account import AccountCreate, AccountRead
from ..services.account_service import AccountService

router = APIRouter()

@router.post("/", response_model=AccountRead)
async def create_account(account_in: AccountCreate, db: Session = Depends(get_db)):
    service = AccountService(db)
    account = service.create_account(account_in)
    return account

@router.get("/{account_id}", response_model=AccountRead)
async def read_account(account_id: int, db: Session = Depends(get_db)):
    service = AccountService(db)
    account = service.get_account(account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account
