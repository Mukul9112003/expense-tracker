from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.expense import Expense


class ExpenseRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, expense_id: int, user_id: int):
        statement = select(Expense).where(
            Expense.expense_id == expense_id,
            Expense.user_id == user_id
        )
        return self.db.scalar(statement)

    def get_all(self, user_id: int):
        statement = (
            select(Expense)
            .where(Expense.user_id == user_id)
            .order_by(Expense.expense_date.desc(), Expense.expense_id.desc())
        )
        return list(self.db.scalars(statement).all())

    def create(self, expense: Expense):
        self.db.add(expense)
        self.db.flush()
        return expense

    def delete(self, expense: Expense):
        self.db.delete(expense)
        self.db.flush()

    def get_total(self, user_id: int):
        statement = select(func.coalesce(func.sum(Expense.amount), 0)).where(
            Expense.user_id == user_id
        )
        return self.db.scalar(statement)