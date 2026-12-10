
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date
from app.api.dependencies import get_db, get_current_user
from app.models.user import User
from app.schemas.expense import ExpenseCreate, ExpenseResponse,ExpenseUpdate
from app.services.expense_service import ExpenseService

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("/", response_model=ExpenseResponse, status_code=status.HTTP_201_CREATED)
def create_expense(
    request: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)

    try:
        return service.create_expense(
            user_id=current_user.user_id,
            category_id=request.category_id,
            amount=request.amount,
            expense_date=request.expense_date,
            note=request.note
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.get("/", response_model=list[ExpenseResponse])
def get_expenses(
    category_id: int | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)
    return service.get_expenses(
        user_id=current_user.user_id,
        category_id=category_id,
        start_date=start_date,
        end_date=end_date,
        search=search
    )


@router.get("/total")
def get_total_expenses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)
    total = service.get_total_expenses(current_user.user_id)

    return {"total_expenses": total}


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)

    try:
        service.delete_expense(
            expense_id=expense_id,
            user_id=current_user.user_id
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
@router.put("/{expense_id}")
def update_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)

    try:
        return service.update_expense(
            expense_id=expense_id,
            user_id=current_user.user_id,
            category_id=expense_data.category_id,
            amount=expense_data.amount,
            expense_date=expense_data.expense_date,
            note=expense_data.note
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
@router.get("/summary/monthly")
def get_monthly_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)
    return service.get_monthly_summary(current_user.user_id)


@router.get("/summary/category")
def get_category_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = ExpenseService(db)
    return service.get_category_summary(current_user.user_id)