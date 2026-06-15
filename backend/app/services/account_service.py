"""Account service for balance queries.
"""

from sqlalchemy.orm import Session
from . import models

class AccountService:
    def __init__(self, db: Session):
        self.db = db

    def get_account(self, user_id: int):
        return self.db.query(models.Account).filter(models.Account.user_id == user_id).first()

    def update_balance(self, account: models.Account, amount: float):
        account.balance += amount
        self.db.commit()
        self.db.refresh(account)
        return account
