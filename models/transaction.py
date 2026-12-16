from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)           # Ex: "Supermercado", "Salário"
    amount = Column(Float, nullable=False)          # Ex: 150.50
    type = Column(String, nullable=False)           # "income" (receita) ou "expense" (despesa)
    category = Column(String, nullable=False)       # Ex: "Alimentação", "Lazer"
    date = Column(DateTime, default=datetime.utcnow) # Data da transação