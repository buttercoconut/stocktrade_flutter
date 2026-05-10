# app/api/stock.py
from fastapi import APIRouter
from app.models.stock import Stock
from app.services.stock_service import list_stocks, get_stock, update_price

router = APIRouter()

@router.get("/", response_model=list[Stock])
def list_stocks_endpoint():
    return list_stocks()

@router.get("/{stock_id}", response_model=Stock)
def get_stock_endpoint(stock_id: int):
    stock = get_stock(stock_id)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock

@router.patch("/{stock_id}/price", response_model=Stock)
def update_price_endpoint(stock_id: int, price: float):
    stock = update_price(stock_id, price)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock

# Simple SSE endpoint for live price updates (demo only)
from fastapi import Request
from starlette.responses import StreamingResponse
import asyncio

async def price_stream():
    while True:
        for stock in list_stocks():
            yield f"data: {stock.symbol} price {stock.price}\n\n"
        await asyncio.sleep(5)

@router.get("/stream")
def stream_prices(request: Request):
    return StreamingResponse(price_stream(), media_type="text/event-stream")
