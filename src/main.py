from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from . import crud
from . import models
from . import schemas
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Expense Tracker API")


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/expenses")
def read_expenses(db: Session = Depends(get_db)):

    return crud.get_expenses(db)


@app.post("/expenses")
def add_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):

    return crud.create_expense(db, expense)


@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int, db: Session = Depends(get_db)):

    return crud.delete_expense(db, expense_id)
