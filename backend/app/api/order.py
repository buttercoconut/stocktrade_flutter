"""Order API endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..services.order_service import OrderService
from ..models import schemas, models
from ..database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.OrderOut)
def place_order(order_in: schemas.OrderCreate, current_user: models.User = Depends(UserService.get_user), db: Session = Depends(get_db)):
    service = OrderService(db)
    order = service.create_order(current_user.id, order_in.stock_id, order_in.quantity, order_in.side)
    return order

@router.get("/", response_model=list[schemas.OrderOut])
def list_orders(current_user: models.User = Depends(UserService.get_user), db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.list_orders(current_user.id)
