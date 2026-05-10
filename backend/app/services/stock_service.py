# app/services/stock_service.py
from typing import List
from app.models.stock import Stock

_stocks: List[Stock] = []
_next_id = 1

# Seed with some demo stocks
for symbol, name, price in [
    ("AAPL", "Apple Inc.", 150.0),
    ("GOOGL", "Alphabet Inc.", 2800.0),
    ("TSLA", "Tesla Inc.", 700.0),
]:
    _stocks.append(Stock(id=_next_id, symbol=symbol, name=name, price=price))
    _next_id += 1


def list_stocks() -> List[Stock]:
    return _stocks


def get_stock(stock_id: int) -> Stock | None:
    return next((s for s in _stocks if s.id == stock_id), None)


def update_price(stock_id: int, price: float) -> Stock | None:
    stock = get_stock(stock_id)
    if stock:
        stock.price = price
    return stock
