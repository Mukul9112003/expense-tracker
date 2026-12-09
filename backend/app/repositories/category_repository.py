from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import Category


class CategoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: int, user_id: int):
        statement = select(Category).where(
            Category.category_id == category_id,
            Category.user_id == user_id
        )
        return self.db.scalar(statement)

    def get_by_name(self, name: str, user_id: int):
        statement = select(Category).where(
            Category.name == name,
            Category.user_id == user_id
        )
        return self.db.scalar(statement)

    def get_all(self, user_id: int):
        statement = select(Category).where(
            Category.user_id == user_id
        )
        return list(self.db.scalars(statement).all())

    def create(self, category: Category):
        self.db.add(category)
        self.db.flush()
        return category

    def delete(self, category: Category):
        self.db.delete(category)
        self.db.flush()