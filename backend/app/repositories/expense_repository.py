from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.category import Category

class ExpenseRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, expense_id: int, user_id: int):
        statement = select(Expense).where(
            Expense.expense_id == expense_id,
            Expense.user_id == user_id
        )
        return self.db.scalar(statement)

    def get_all(
    self,
    user_id: int,
    category_id: int | None = None,
    start_date=None,
    end_date=None,
    search: str | None = None
):
        statement = select(Expense).where(Expense.user_id == user_id)

        if category_id is not None:
            statement = statement.where(Expense.category_id == category_id)

        if start_date is not None:
            statement = statement.where(Expense.expense_date >= start_date)

        if end_date is not None:
            statement = statement.where(Expense.expense_date <= end_date)
        if search:
            statement = statement.where(Expense.note.ilike(f"%{search}%"))
        statement = statement.order_by(Expense.expense_date.desc(),Expense.expense_id.desc())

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
    def update(self, expense: Expense):
        self.db.flush()
        return expense
    def get_monthly_summary(self, user_id: int):
        statement = (
            select(
                func.date_format(Expense.expense_date, "%Y-%m").label("month"),func.sum(Expense.amount).label("total")).where(Expense.user_id == user_id).group_by(func.date_format(Expense.expense_date, "%Y-%m")).order_by(func.date_format(Expense.expense_date, "%Y-%m"))
                )

        return [
            {"month": row.month, "total": float(row.total)}
            for row in self.db.execute(statement)
        ]


    def get_category_summary(self, user_id: int):
        statement = (
        select(Category.name.label("category"),func.sum(Expense.amount).label("total")).join(Category, Expense.category_id == Category.category_id).where(Expense.user_id == user_id).group_by(Category.category_id, Category.name).order_by(func.sum(Expense.amount).desc()))
        return [
            {"category": row.category, "total": float(row.total)}
            for row in self.db.execute(statement)
        ]