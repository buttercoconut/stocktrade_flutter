"""Order service handling trade logic.
"""

from sqlalchemy.orm import Session
from . import models
from ..config import settings

class OrderService:
    def __init__(self, db: Session):
        self.db = db

    def create_order(self, user_id: int, stock_id: int, quantity: int, side: str):
        stock = self.db.query(models.Stock).filter(models.Stock.id == stock_id).first()
        if not stock:
            raise ValueError("Stock not found")
        price = stock.price
        order = models.Order(
            user_id=user_id,
            stock_id=stock_id,
            quantity=quantity,
            price=price,
            side=side,
            status="executed",  # Simplified: immediate execution
        )
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def list_orders(self, user_id: int):
        return self.db.query(models.Order).filter(models.Order.user_id == user_id).all()
