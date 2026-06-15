"""Configuration settings using Pydantic BaseSettings.

Environment variables can override defaults.
"""

from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    APP_NAME: str = Field("StockTrade API", env="APP_NAME")
    VERSION: str = Field("0.1.0", env="APP_VERSION")
    DATABASE_URL: str = Field("postgresql://user:pass@localhost:5432/stocktrade", env="DATABASE_URL")
    REDIS_URL: str = Field("redis://localhost:6379/0", env="REDIS_URL")
    SECRET_KEY: str = Field("supersecret", env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")

settings = Settings()
