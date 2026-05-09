"""User API router.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.user import UserCreate, UserRead
from ..services.user_service import UserService

router = APIRouter()

@router.post("/", response_model=UserRead)
async def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    if service.get_user_by_username(user_in.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    user = service.create_user(user_in)
    return user

@router.get("/{user_id}", response_model=UserRead)
async def read_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
