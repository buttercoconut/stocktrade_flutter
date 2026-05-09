"""Stock API router.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.stock import StockBase, StockRead
from ..services.stock_service import StockService

router = APIRouter()

@router.post("/", response_model=StockRead)
async def create_stock(stock_in: StockBase, db: Session = Depends(get_db)):
    service = StockService(db)
    stock = service.create_stock(stock_in)
    return stock

@router.get("/{stock_id}", response_model=StockRead)
async def read_stock(stock_id: int, db: Session = Depends(get_db)):
    service = StockService(db)
    stock = service.get_stock(stock_id)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock
