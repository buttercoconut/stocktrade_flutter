"""Database session dependency.

In a real project you would create an engine and sessionmaker here.
For this template we expose a placeholder get_db generator.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from ..config import settings

engine = create_engine(settings.DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
