"""Stock service for price lookup and updates.
"""

from sqlalchemy.orm import Session
from . import models

class StockService:
    def __init__(self, db: Session):
        self.db = db

    def get_stock(self, symbol: str):
        return self.db.query(models.Stock).filter(models.Stock.symbol == symbol).first()

    def list_stocks(self):
        return self.db.query(models.Stock).all()

    def update_price(self, stock: models.Stock, price: float):
        stock.price = price
        self.db.commit()
        self.db.refresh(stock)
        return stock
