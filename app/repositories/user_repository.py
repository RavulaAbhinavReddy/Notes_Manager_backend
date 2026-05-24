from app.models.user import User
from app.core.security import hash_password


class UserRepository:

    def create_user(
            self,
            db,
            user_data
    ):

        new_user = User(

            username=user_data.username,

            email=user_data.email,

            password=hash_password(
                user_data.password
            )
        )

        db.add(new_user)

        db.commit()

        db.refresh(new_user)

        return new_user


    def get_user_by_email(
            self,
            db,
            email
    ):

        return db.query(
            User
        ).filter(
            User.email == email
        ).first()