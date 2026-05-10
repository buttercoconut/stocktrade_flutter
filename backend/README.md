# Stock Trading Backend

## Overview

This backend implements a simple stock‑trading API using **FastAPI** (Python).  It exposes CRUD endpoints for users, accounts, stocks and orders, and includes a lightweight SSE stream for live price updates.

## Tech Stack

- **Python 3.11**
- **FastAPI** – Web framework
- **Uvicorn** – ASGI server
- **Starlette** – StreamingResponse for SSE
- **SQLite** (in‑memory) – for demo persistence (replace with PostgreSQL/MySQL in production)
- **Pydantic** – Data validation
- **Docker** – containerization (see `docker-compose.yml`)

## Running the Service

```bash
uvicorn app.main:app --reload
```

Or use the provided Docker Compose:

```bash
docker compose up --build
```

## Endpoints

- `POST /api/user/` – Create a new user
- `GET /api/user/` – List all users
- `GET /api/user/{id}` – Retrieve a user
- `POST /api/account/` – Create an account for a user
- `GET /api/account/` – List all accounts
- `PATCH /api/account/{id}/balance` – Update account balance
- `GET /api/stock/` – List all stocks
- `GET /api/stock/{id}` – Retrieve a stock
- `PATCH /api/stock/{id}/price` – Update stock price
- `GET /api/stock/stream` – SSE stream of live prices
- `POST /api/order/` – Place an order
- `GET /api/order/` – List all orders

## Notes

- The current implementation uses in‑memory data structures for simplicity.  Replace the service layer with real database access (SQLAlchemy, Django ORM, etc.) as needed.
- Authentication, rate‑limiting and advanced error handling are omitted for brevity.

---

## Example Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Requirements

- `fastapi`
- `uvicorn`
- `pydantic`
- `typing`
- `starlette`

## Dependencies

```text
fastapi==0.95.0
uvicorn==0.22.0
pydantic==1.10.7
```
