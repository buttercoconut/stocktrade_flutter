# app/services/user_service.py
from typing import List
from app.models.user import User, UserCreate

# In a real app this would interface with a database
# Here we use an in-memory list for demo purposes
_users: List[User] = []
_next_id = 1


def create_user(user_in: UserCreate) -> User:
    global _next_id
    user = User(id=_next_id, email=user_in.email, full_name=user_in.full_name, is_active=True)
    _next_id += 1
    _users.append(user)
    return user


def get_user(user_id: int) -> User | None:
    return next((u for u in _users if u.id == user_id), None)


def list_users() -> List[User]:
    return _users
