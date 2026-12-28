# Creamos el segundo router.

from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from sqlalchemy.orm import Session
from ..database import get_db
from  .. import schemas, models, auth

# Creamos el router.
router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

# Endpoint 1 — Crear gasto (POST)
@router.post("/", response_model=schemas.ExpenseResponse, status_code=status.HTTP_201_CREATED)
def crear_gasto(expense: schemas.ExpenseCreate,current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    new_expense = models.Expense(**expense.model_dump(), user_id=current_user.id)
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense

# Segundo endpoint Listar mis gastos
@router.get("/", response_model=List[schemas.ExpenseResponse])
def list_gasto(db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    list_expense = db.query(models.Expense).filter(
        models.Expense.user_id == current_user.id
    ).all()
    return list_expense

# Último endpoint de listar mis gastos. En este caso borrarlo o eliminarlo.
@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def dlt_gasto(expense_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    existing_expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id,
        models.Expense.user_id == current_user.id
    ).first()

    if not existing_expense:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
   
    db.delete(existing_expense)
    db.commit()
    