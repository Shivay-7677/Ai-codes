from decimal import Decimal
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from config.database import Base, engine, get_db
from config.logger import logger
from models import Department, Employee  # ensure models are registered before create_all
from schemas.department_schema import (
    DepartmentCreate, DepartmentUpdate, DepartmentOut, DepartmentWithEmployees
)
from schemas.employee_schema import (
    EmployeeCreate, EmployeeUpdate, EmployeeOut, EmployeeWithDepartment, DepartmentSummary
)
from services import department_service as dept
from services import employee_service as emp

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee and Department Management API", version="1.0.0")

@app.get("/")
def home():
    return {"message": "Employee and Department Management API is running"}

# Department endpoints (5)
@app.post("/departments", response_model=DepartmentOut, status_code=status.HTTP_201_CREATED)
def create_department(payload: DepartmentCreate, db: Session = Depends(get_db)):
    return dept.create_department(db, payload)

@app.get("/departments", response_model=list[DepartmentOut])
def list_departments(db: Session = Depends(get_db)):
    return dept.list_departments(db)

@app.get("/departments/{department_id}", response_model=DepartmentWithEmployees)
def get_department(department_id: int, db: Session = Depends(get_db)):
    return dept.get_department(db, department_id)

@app.put("/departments/{department_id}", response_model=DepartmentOut)
def update_department(department_id: int, payload: DepartmentUpdate, db: Session = Depends(get_db)):
    return dept.update_department(db, department_id, payload)

@app.delete("/departments/{department_id}")
def delete_department(department_id: int, db: Session = Depends(get_db)):
    return dept.delete_department(db, department_id)

# Employee endpoints (static paths must be registered before /employees/{employee_id})
@app.post("/employees", response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return emp.create_employee(db, payload)

@app.get("/employees/search", response_model=list[EmployeeOut])
def search_employees(
    min_amount: Decimal = Query(..., ge=0),
    max_amount: Decimal = Query(..., gt=0),
    db: Session = Depends(get_db),
):
    return emp.search_salary(db, min_amount, max_amount)

@app.get("/employees/filter", response_model=list[EmployeeOut])
def filter_employees(
    department_id: Optional[int] = Query(None, ge=1),
    status_value: Optional[str] = Query(None, alias="status"),
    db: Session = Depends(get_db),
):
    if status_value is not None:
        status_value = status_value.strip().title()
        if status_value not in {"Active", "Inactive"}:
            raise HTTPException(status_code=400, detail="status must be Active or Inactive")
    return emp.filter_employees(db, department_id, status_value)

@app.get("/employees/top", response_model=list[EmployeeOut])
def top_employees(limit: int = Query(3, ge=1, le=100), db: Session = Depends(get_db)):
    return emp.top_employees(db, limit)

@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(db: Session = Depends(get_db)):
    return emp.list_employees(db)

@app.get("/employees/{employee_id}", response_model=EmployeeWithDepartment)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    return emp.get_employee(db, employee_id)

@app.put("/employees/{employee_id}", response_model=EmployeeOut)
def update_employee(employee_id: int, payload: EmployeeUpdate, db: Session = Depends(get_db)):
    return emp.update_employee(db, employee_id, payload)

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    return emp.delete_employee(db, employee_id)

@app.get("/departments/{department_id}/summary", response_model=DepartmentSummary)
def get_department_summary(department_id: int, db: Session = Depends(get_db)):
    return dept.department_summary(db, department_id)

@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request, exc):
    logger.exception("Unhandled SQLAlchemy error: %s", exc)
    return HTTPException(status_code=500, detail="Database operation failed")
