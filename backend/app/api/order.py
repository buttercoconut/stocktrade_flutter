# app/api/order.py
from fastapi import APIRouter, HTTPException
from app.models.order import OrderCreate, Order
from app.services.order_service import place_order, list_orders

router = APIRouter()

@router.post("/", response_model=Order)
def place_order_endpoint(order_in: OrderCreate):
    return place_order(order_in)

@router.get("/", response_model=list[Order])
def list_orders_endpoint():
    return list_orders()
