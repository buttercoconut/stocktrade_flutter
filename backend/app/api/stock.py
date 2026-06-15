"""Stock API endpoints.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..services.stock_service import StockService
from ..models import schemas
from ..database import get_db

router = APIRouter()

@router.get("/", response_model=list[schemas.StockOut])
def list_stocks(db: Session = Depends(get_db)):
    service = StockService(db)
    return service.list_stocks()

@router.get("/{symbol}", response_model=schemas.StockOut)
def get_stock(symbol: str, db: Session = Depends(get_db)):
    service = StockService(db)
    stock = service.get_stock(symbol)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock
