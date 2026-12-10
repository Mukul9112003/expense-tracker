
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    category_id: int
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )
    expense_date: date
    note: str | None = Field(default=None, max_length=255)


class ExpenseResponse(BaseModel):
    expense_id: int
    category_id: int
    amount: Decimal
    expense_date: date
    note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
class ExpenseUpdate(BaseModel):
    category_id: int
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    expense_date: date
    note: str | None = Field(default=None, max_length=255)