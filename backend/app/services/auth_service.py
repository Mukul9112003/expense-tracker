from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    def register(self, name: str, email: str, password: str):
        existing_user = self.user_repository.get_by_email(email)

        if existing_user:
            raise ValueError("Email is already registered")

        user = User(
            name=name,
            email=email,
            password_hash=hash_password(password)
        )

        try:
            self.user_repository.create(user)
            self.db.commit()
            self.db.refresh(user)
            return user

        except Exception:
            self.db.rollback()
            raise

    def login(self, email: str, password: str):
        user = self.user_repository.get_by_email(email)

        if not user or not verify_password(password, user.password_hash):
            raise ValueError("Invalid email or password")

        access_token = create_access_token(user.user_id)

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }