# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import user, account, stock, order

app = FastAPI(title="StockTrade API", version="1.0.0")

# Allow CORS for Flutter app (assuming localhost:3000 for dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router, prefix="/api/user", tags=["user"])
app.include_router(account.router, prefix="/api/account", tags=["account"])
app.include_router(stock.router, prefix="/api/stock", tags=["stock"])
app.include_router(order.router, prefix="/api/order", tags=["order"])

@app.get("/")
async def root():
    return {"message": "Welcome to StockTrade API"}
