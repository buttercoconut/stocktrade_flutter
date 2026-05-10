# app/api/user.py
from fastapi import APIRouter, HTTPException
from app.models.user import UserCreate, User
from app.services.user_service import create_user, get_user, list_users

router = APIRouter()

@router.post("/", response_model=User)
def create_user_endpoint(user_in: UserCreate):
    return create_user(user_in)

@router.get("/", response_model=list[User])
def list_users_endpoint():
    return list_users()

@router.get("/{user_id}", response_model=User)
def get_user_endpoint(user_id: int):
    user = get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
