from sqlalchemy import Column, Integer, String, Numeric, Date
from .database import Base


class Expense(Base):

    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    amount = Column(Numeric)
    category = Column(String)
    description = Column(String)
    expense_date = Column(Date)
