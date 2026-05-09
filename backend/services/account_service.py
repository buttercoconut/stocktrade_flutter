"""Service layer for account operations.
"""

from sqlalchemy.orm import Session
from ..models.account import Account, AccountCreate, AccountRead

class AccountService:
    def __init__(self, db: Session):
        self.db = db

    def get_account(self, account_id: int) -> Account | None:
        return self.db.query(Account).filter(Account.id == account_id).first()

    def create_account(self, account_in: AccountCreate) -> Account:
        db_account = Account(**account_in.dict())
        self.db.add(db_account)
        self.db.commit()
        self.db.refresh(db_account)
        return db_account
