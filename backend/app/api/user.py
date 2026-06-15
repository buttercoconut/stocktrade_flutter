"""User API endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..config import settings
from ..services.user_service import UserService
from ..models import schemas, models
from ..database import get_db

router = APIRouter()

@router.post("/register", response_model=schemas.UserOut)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    if service.get_user_by_username(user_in.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    user = service.create_user(user_in)
    return user

@router.post("/login")
def login(form_data: schemas.UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.authenticate(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = service.create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response_model=schemas.UserOut)
def read_me(current_user: models.User = Depends(UserService.get_user)):
    return current_user
