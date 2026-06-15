"""FastAPI application entry point.

This module sets up the FastAPI app, includes routers, and configures
database and cache connections.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import user, account, stock, order
from .config import settings

# Database and cache initialization (placeholder)
# In a real project, you would set up SQLAlchemy engine, sessionmaker,
# and Redis client here.

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

# Allow CORS for mobile clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router, prefix="/api/user", tags=["user"])
app.include_router(account.router, prefix="/api/account", tags=["account"])
app.include_router(stock.router, prefix="/api/stock", tags=["stock"])
app.include_router(order.router, prefix="/api/order", tags=["order"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
