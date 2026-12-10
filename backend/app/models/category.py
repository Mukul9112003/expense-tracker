
from datetime import datetime
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models.user import User
    from app.models.expense import Expense
from sqlalchemy import (
    Integer,
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func,
    and_
)
from sqlalchemy.orm import Mapped, mapped_column, relationship,foreign

from app.db.base import Base


class Category(Base):

    __tablename__ = "categories"

    __table_args__ = (
        UniqueConstraint("user_id", "name", name="uq_user_category_name"),
        UniqueConstraint("user_id", "category_id", name="uq_user_category_id"),
    )

    category_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="categories"
    )

    
    expenses: Mapped[list["Expense"]] = relationship(
    "Expense",
    back_populates="category",
    primaryjoin="and_(foreign(Expense.category_id) == Category.category_id, "
                "Expense.user_id == Category.user_id"
                ")"
)

