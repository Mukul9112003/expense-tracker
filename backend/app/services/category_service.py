from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository


class CategoryService:

    def __init__(self, db: Session):
        self.db = db
        self.category_repository = CategoryRepository(db)

    def create_category(self, user_id: int, name: str):
        existing_category = self.category_repository.get_by_name(
            name, user_id
        )

        if existing_category:
            raise ValueError("Category already exists")

        category = Category(
            user_id=user_id,
            name=name
        )

        try:
            self.category_repository.create(category)
            self.db.commit()
            self.db.refresh(category)
            return category

        except Exception:
            self.db.rollback()
            raise

    def get_categories(self, user_id: int):
        return self.category_repository.get_all(user_id)

    def delete_category(self, category_id: int, user_id: int):
        category = self.category_repository.get_by_id(
            category_id, user_id
        )

        if category is None:
            raise ValueError("Category not found")

        try:
            self.category_repository.delete(category)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise