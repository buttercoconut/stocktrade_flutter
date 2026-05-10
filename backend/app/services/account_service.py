# app/services/account_service.py
from typing import List
from app.models.account import Account

_accounts: List[Account] = []
_next_id = 1


def create_account(user_id: int, balance: float = 0.0) -> Account:
    global _next_id
    account = Account(id=_next_id, user_id=user_id, balance=balance, is_active=True)
    _next_id += 1
    _accounts.append(account)
    return account


def get_account(account_id: int) -> Account | None:
    return next((a for a in _accounts if a.id == account_id), None)


def list_accounts() -> List[Account]:
    return _accounts


def update_balance(account_id: int, amount: float) -> Account | None:
    account = get_account(account_id)
    if account:
        account.balance += amount
    return account
