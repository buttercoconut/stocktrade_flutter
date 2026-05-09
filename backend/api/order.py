"""Order API router.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.order import OrderCreate, OrderRead
from ..services.order_service import OrderService

router = APIRouter()

@router.post("/", response_model=OrderRead)
async def create_order(order_in: OrderCreate, db: Session = Depends(get_db)):
    service = OrderService(db)
    order = service.create_order(order_in)
    return order

@router.get("/{order_id}", response_model=OrderRead)
async def read_order(order_id: int, db: Session = Depends(get_db)):
    service = OrderService(db)
    order = service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
