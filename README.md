# Customer and Order Management API

FastAPI + SQLAlchemy + MySQL implementation of the supplied assessment.

## 1. Create the database in MySQL Workbench

```sql
CREATE DATABASE sales_db;
```

## 2. Setup

```bash
python -m venv venv
```

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and enter your MySQL password privately:
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_actual_password
DB_NAME=sales_db
```

Do not upload `.env` to GitHub. Add `.env` to `.gitignore`.

## 3. Run

```bash
uvicorn main:app --reload
```

Open Swagger UI at http://127.0.0.1:8000/docs

Tables are created automatically on first startup by SQLAlchemy.

## 4. Suggested test order

1. POST /customers (create at least two customers)
2. POST /orders (create orders using those customer IDs)
3. GET /customers and GET /orders
4. GET /customers/{customer_id} and GET /orders/{order_id}
5. PUT and DELETE endpoints
6. Search, filter, summary and top endpoints
7. Test invalid data and business rules

## Important rules implemented

- Customer names are unique and at least 2 characters.
- Order references are at least 2 characters.
- Amount must be positive.
- Payment method is Card or UPI.
- Customer must exist and be Active when an order is created or reassigned.
- Status is Active or Inactive.
- A customer with orders cannot be deleted.
- Static `/orders/search`, `/orders/filter`, `/orders/top` routes are registered before `/orders/{order_id}`.
- Database failures are rolled back and logged.
