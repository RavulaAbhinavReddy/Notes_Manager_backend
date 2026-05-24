from app.repositories.user_repository import UserRepository
from app.core.security import (
    verify_password,
    create_access_token
)


class UserService:

    def __init__(self):

        self.repository = UserRepository()


    def create_user(
            self,
            db,
            user_data
    ):

        return self.repository.create_user(
            db,
            user_data
        )


    def login_user(
            self,
            db,
            login_data
    ):

        user = self.repository.get_user_by_email(
            db,
            login_data.email
        )

        if not user:
            return {
                "message":"User not found"
            }

        if not verify_password(
            login_data.password,
            user.password
        ):
            return {
                "message":"Invalid password"
            }

        token = create_access_token(
            {
                "sub": user.email
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }