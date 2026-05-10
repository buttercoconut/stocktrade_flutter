# app/api/account.py
from fastapi import APIRouter, HTTPException
from app.models.account import Account
from app.services.account_service import create_account, get_account, list_accounts, update_balance

router = APIRouter()

@router.post("/", response_model=Account)
def create_account_endpoint(user_id: int, balance: float = 0.0):
    return create_account(user_id, balance)

@router.get("/", response_model=list[Account])
def list_accounts_endpoint():
    return list_accounts()

@router.get("/{account_id}", response_model=Account)
def get_account_endpoint(account_id: int):
    account = get_account(account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@router.patch("/{account_id}/balance", response_model=Account)
def update_balance_endpoint(account_id: int, amount: float):
    account = update_balance(account_id, amount)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account
