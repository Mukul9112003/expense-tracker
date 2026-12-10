
from datetime import date, datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.category import Category
from sqlalchemy import (
    Integer,
    String,
    Date,
    DateTime,
    DECIMAL,
    ForeignKey,
    ForeignKeyConstraint,
    CheckConstraint,
    func,
    and_
)
from sqlalchemy.orm import Mapped, mapped_column, relationship, foreign

from app.db.base import Base


class Expense(Base):

    __tablename__ = "expenses"

    __table_args__ = (
        ForeignKeyConstraint(
            ["user_id", "category_id"],
            ["categories.user_id", "categories.category_id"],
            ondelete="RESTRICT",
            name="fk_expense_user_category"
        ),
        CheckConstraint("amount > 0", name="ck_expense_amount_positive"),
    )

    expense_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False
    )

    category_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    amount: Mapped[DECIMAL] = mapped_column(
        DECIMAL(12, 2),
        nullable=False
    )

    expense_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    note: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="expenses"
    )

    category: Mapped["Category"] = relationship(
        back_populates="expenses",
        primaryjoin=lambda: and_(
        foreign(Expense.category_id) == Category.category_id,
        Expense.user_id == Category.user_id
    )
    )
