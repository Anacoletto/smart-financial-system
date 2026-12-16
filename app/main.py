from fastapi import FastAPI
from app.database import engine, Base
from app.routers import transactions

# Cria as tabelas no banco de dados automaticamente ao iniciar (se não existirem)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Financeiro Inteligente", version="1.0")

# Registra a rota de transações
app.include_router(transactions.router)

@app.get("/")
def leia_raiz():
    return {"mensagem": "O sistema financeiro está online e conectado ao banco de dados!"}