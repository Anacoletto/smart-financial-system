# 💰 Sistema Financeiro Inteligente

![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-7F00FF?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

> API e plataforma de gerenciamento e inteligência financeira pessoal desenvolvida em **Python** e **FastAPI**, projetada para auxiliar no controle de gastos (`income` e `expense`), visualização via dashboard e construção de hábitos financeiros saudáveis.

---

## 📋 Sobre o Projeto

Este projeto tem como objetivo central transformar o controle financeiro pessoal em uma experiência clara, estruturada e educativa. A aplicação está sendo construída de forma modular para unir **organização de transações**, **dashboards analíticos** e, nas próximas etapas, um **assistente inteligente (Chatbot com IA)** capaz de analisar o saldo disponível e sugerir estratégias práticas para poupar e aumentar o patrimônio.

> 🚧 **Status do Projeto:** Em desenvolvimento ativo (Fase 1 — Estruturação da API Back-End e Modelagem de Dados).

---

## ⚙️ Funcionalidades e Roadmap

### ✅ Fase 1: Back-End e Persistência (Implementado / Em andamento)
- [x] Configuração da API RESTful utilizando **FastAPI** e **Uvicorn** (`Sistema Financeiro Inteligente v1.0`)
- [x] Conexão com banco de dados via **SQLAlchemy** com criação automática de tabelas e injeção de dependência (`get_db`)
- [x] Validação e serialização de dados com **Pydantic** (`TransactionBase`, `TransactionCreate` e `TransactionResponse`)
- [x] Roteamento modularizado para gestão de transações financeiras (`income` e `expense` por categoria)
- [x] Configuração segura via variáveis de ambiente (`python-dotenv`)

### 🔄 Fase 2: Dashboard Analítico (Próximos passos)
- [ ] Endpoints de agregação por categoria, período e balanço mensal (receitas vs. despesas)
- [ ] Interface web / Dashboard interativo para visualização gráfica dos hábitos de consumo
- [ ] Sistema de metas mensais e alertas de orçamento

### 🤖 Fase 3: Inteligência Financeira & Chatbot (Visão futura)
- [ ] Integração com **LLMs / Chatbot Consultor** para análise de sobra salarial
- [ ] Recomendações personalizadas de hábitos financeiros e alocação para aumento de patrimônio

---

## 📂 Estrutura do Projeto

```text
├── app/
│   ├── routers/
│   │   └── transactions.py   # Rotas e endpoints de transações
│   ├── schemas/
│   │   └── transaction.py    # Schemas Pydantic de entrada e saída
│   ├── database.py           # Configuração do SQLAlchemy, engine e sessão
│   └── main.py               # Inicialização da aplicação FastAPI e rotas principais
├── requirements.txt          # Dependências do projeto
└── README.md                 # Documentação do projeto
```

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Framework Web:** FastAPI & Uvicorn
* **ORM & Banco de Dados:** SQLAlchemy & SQLite (com suporte preparado para PostgreSQL via `psycopg2`)
* **Validação & Configuração:** Pydantic & Python-Dotenv
* **Controle de Versão:** Git & GitHub

---

## 🚀 Como Executar o Projeto Localmente

1. **Baixe os arquivos do repositório** para uma pasta local.

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   ```

3. **Instale as dependências do projeto:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure a variável de ambiente:**
   Crie um arquivo `.env` na raiz do projeto contendo:
   ```env
   DATABASE_URL=sqlite:///./financas.db
   ```

5. **Inicie o servidor:**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Acesse a documentação interativa:**
   Abra o navegador em `http://127.0.0.1:8000/docs` para visualizar e testar os endpoints via Swagger UI.

---

## 👩‍💻 Autora

Desenvolvido por **Ana Beatriz Pereira Coletto**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-7F00FF?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ana-beatriz-pereira-coletto)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Anacoletto)
````[cite: 10, 11, 12, 13]

É só clicar no botão de copiar no canto superior direito desta caixinha e colar direto lá no GitHub!
