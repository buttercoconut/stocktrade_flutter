"""Service layer for stock operations.
"""

from sqlalchemy.orm import Session
from ..models.stock import Stock, StockBase, StockRead

class StockService:
    def __init__(self, db: Session):
        self.db = db

    def get_stock(self, stock_id: int) -> Stock | None:
        return self.db.query(Stock).filter(Stock.id == stock_id).first()

    def create_stock(self, stock_in: StockBase) -> Stock:
        db_stock = Stock(**stock_in.dict())
        self.db.add(db_stock)
        self.db.commit()
        self.db.refresh(db_stock)
        return db_stock
