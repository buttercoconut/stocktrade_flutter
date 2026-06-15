"""Account API endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..services.account_service import AccountService
from ..models import schemas, models
from ..database import get_db

router = APIRouter()

@router.get("/balance", response_model=schemas.AccountOut)
def get_balance(current_user: models.User = Depends(UserService.get_user), db: Session = Depends(get_db)):
    service = AccountService(db)
    account = service.get_account(current_user.id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account
