# Employee and Department Management API

A FastAPI + SQLAlchemy + MySQL practice project based on the supplied assessment.

## 1. Requirements
- Python 3.10+
- MySQL Server and MySQL Workbench
- VS Code

## 2. Create the database
Run this in MySQL Workbench:

```sql
CREATE DATABASE hr_db;
```

## 3. Setup Python environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then enter your own MySQL password in `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=YOUR_PASSWORD
DB_NAME=hr_db
```

Do not upload `.env` to GitHub. `.gitignore` already excludes it.

## 4. Run the API

From the project root:

```powershell
uvicorn main:app --reload
```

Open Swagger UI: http://127.0.0.1:8000/docs

The app creates the `departments` and `employees` tables automatically.

## 5. Insert the assessment sample data

Run the following in MySQL Workbench after starting the app (or after tables have been created):

```sql
INSERT INTO departments (department_name, description, status) VALUES
('Engineering', 'Department record 1', 'Active'),
('Finance', 'Department record 2', 'Active'),
('HR', 'Department record 3', 'Active'),
('Sales', 'Department record 4', 'Active'),
('Operations', 'Department record 5', 'Active');

INSERT INTO employees (employee_name, salary, city, department_id, status) VALUES
('Aarav', 65000, 'Noida', 1, 'Active'),
('Diya', 75000, 'Pune', 1, 'Active'),
('Kabir', 52000, 'Noida', 2, 'Active'),
('Meera', 58000, 'Pune', 2, 'Active'),
('Rohan', 45000, 'Noida', 3, 'Active'),
('Isha', 48000, 'Pune', 3, 'Active'),
('Arjun', 62000, 'Noida', 4, 'Active'),
('Tara', 68000, 'Pune', 4, 'Active'),
('Vikram', 55000, 'Noida', 5, 'Active'),
('Neha', 59000, 'Pune', 5, 'Active');
```

If you insert sample data more than once, duplicate department names will trigger the unique constraint. Empty the tables first or use a fresh database.

## 6. Endpoints (14 required)

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/departments` | Create department |
| GET | `/departments` | List departments |
| GET | `/departments/{department_id}` | Department with employees |
| PUT | `/departments/{department_id}` | Update department |
| DELETE | `/departments/{department_id}` | Delete only if it has no employees |
| POST | `/employees` | Create employee |
| GET | `/employees` | List employees |
| GET | `/employees/{employee_id}` | Employee with department |
| PUT | `/employees/{employee_id}` | Update employee |
| DELETE | `/employees/{employee_id}` | Delete employee |
| GET | `/employees/search?min_amount=1000&max_amount=5000` | Inclusive salary range |
| GET | `/employees/filter?department_id=1&status=Active` | Filter by department/status |
| GET | `/departments/{department_id}/summary` | Salary statistics |
| GET | `/employees/top?limit=3` | Highest salaries; ID ascending for ties |

## 7. Important implementation notes
- Static employee routes (`search`, `filter`, `top`) are declared before `/employees/{employee_id}`.
- Pydantic validates names, salary, city and status.
- Employee creation/reassignment checks that the department exists and is Active.
- Department deletion is blocked while employees are assigned.
- Salary summary returns zero count/total and null average/minimum/maximum when a department has no employees.
- Duplicate department names return HTTP 409.
- Failed database writes are rolled back.
- Logs are written to `logs/application.log`.

## 8. Test examples in Swagger

Create department:
```json
{
  "department_name": "Engineering",
  "description": "Department record 1",
  "status": "Active"
}
```

Create employee:
```json
{
  "employee_name": "Aarav",
  "salary": 65000,
  "city": "Noida",
  "department_id": 1,
  "status": "Active"
}
```

Try the advanced endpoints:
- `/employees/search?min_amount=50000&max_amount=70000`
- `/employees/filter?department_id=1&status=Active`
- `/departments/1/summary`
- `/employees/top?limit=3`
