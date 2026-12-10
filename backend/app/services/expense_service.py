
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository
from app.repositories.category_repository import CategoryRepository


class ExpenseService:
    def __init__(self, db: Session):
        self.db = db
        self.expense_repository = ExpenseRepository(db)
        self.category_repository = CategoryRepository(db)

    def create_expense(
        self,
        user_id: int,
        category_id: int,
        amount,
        expense_date,
        note: str | None
    ):
        category = self.category_repository.get_by_id(
            category_id=category_id,
            user_id=user_id
        )

        if category is None:
            raise ValueError("Category not found")

        expense = Expense(
            user_id=user_id,
            category_id=category_id,
            amount=amount,
            expense_date=expense_date,
            note=note
        )

        try:
            self.expense_repository.create(expense)
            self.db.commit()
            self.db.refresh(expense)
            return expense
        except Exception:
            self.db.rollback()
            raise

    def get_expenses(self, user_id: int):
        return self.expense_repository.get_all(user_id)

    def get_total_expenses(self, user_id: int):
        return self.expense_repository.get_total(user_id)

    def delete_expense(self, expense_id: int, user_id: int):
        expense = self.expense_repository.get_by_id(
            expense_id=expense_id,
            user_id=user_id
        )

        if expense is None:
            raise ValueError("Expense not found")

        try:
            self.expense_repository.delete(expense)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
