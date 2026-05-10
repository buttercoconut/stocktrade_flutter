# app/services/order_service.py
from typing import List
from datetime import datetime
from app.models.order import Order, OrderCreate
from app.services.account_service import update_balance

_orders: List[Order] = []
_next_id = 1


def place_order(order_in: OrderCreate) -> Order:
    global _next_id
    order = Order(
        id=_next_id,
        user_id=order_in.user_id,
        stock_id=order_in.stock_id,
        quantity=order_in.quantity,
        price=order_in.price,
        side=order_in.side,
        status="completed",
        created_at=datetime.utcnow(),
    )
    _next_id += 1
    _orders.append(order)

    # Simple balance adjustment for demo
    if order.side == "buy":
        update_balance(order.user_id, -order.price * order.quantity)
    else:
        update_balance(order.user_id, order.price * order.quantity)

    return order


def list_orders() -> List[Order]:
    return _orders
