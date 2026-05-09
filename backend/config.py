"""Configuration settings for the backend.

Uses Pydantic's BaseSettings to load environment variables.
"""

from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_TITLE: str = "StockTrade API"
    APP_DESCRIPTION: str = "Backend for the StockTrade Flutter app"
    APP_VERSION: str = "0.1.0"
    DATABASE_URL: str = "sqlite:///./stocktrade.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
