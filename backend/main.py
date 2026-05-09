"""Main entry point for the FastAPI backend.

This file sets up the FastAPI application, includes routers for each
module (users, accounts, stocks, orders) and configures the database
connection using SQLAlchemy.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .api import user, account, stock, order
from .database import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_TITLE,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
)

# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(account.router, prefix="/accounts", tags=["accounts"])
app.include_router(stock.router, prefix="/stocks", tags=["stocks"])
app.include_router(order.router, prefix="/orders", tags=["orders"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
