from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.dependencies.auth_dependency import get_current_user
from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies.database_dependency import get_db
from app.schemas.user import (
    UserCreate,
    UserResponse
)
from app.services.user_service import UserService


router = APIRouter()

user_service = UserService()


@router.post(
    "/register",
    response_model=UserResponse
)
def register_user(
        user: UserCreate,
        db: Session = Depends(get_db)
):

    return user_service.create_user(
        db,
        user
    )
@router.post("/login")
def login_user(
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: Session = Depends(get_db)
):

    class LoginData:
        email = form_data.username
        password = form_data.password

    return user_service.login_user(
        db,
        LoginData
    )
@router.get("/profile")
def profile(
        current_user=Depends(
            get_current_user
        )
):

    return {
        "message":
        f"Welcome {current_user}"
    }