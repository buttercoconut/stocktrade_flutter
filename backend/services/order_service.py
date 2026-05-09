"""Service layer for order operations.
"""

from sqlalchemy.orm import Session
from ..models.order import Order, OrderCreate, OrderRead, OrderStatus

class OrderService:
    def __init__(self, db: Session):
        self.db = db

    def create_order(self, order_in: OrderCreate) -> Order:
        db_order = Order(**order_in.dict())
        self.db.add(db_order)
        self.db.commit()
        self.db.refresh(db_order)
        return db_order

    def get_order(self, order_id: int) -> Order | None:
        return self.db.query(Order).filter(Order.id == order_id).first()

    def update_status(self, order_id: int, status: OrderStatus) -> Order | None:
        order = self.get_order(order_id)
        if order:
            order.status = status
            self.db.commit()
            self.db.refresh(order)
        return order
