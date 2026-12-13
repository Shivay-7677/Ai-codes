from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal

from models.employee_model import Employee
from schemas.employee_schema import (EmployeeCreate,EmployeeBase,EmployeeResponse)
from schemas.department_schema import (DepartmentCreate, DepartmentResponse)
from services import employee_service,department_service

from models.employee_model import Employee
from models.department_model import Department

try:
    Base.metadata.create_all(bind=engine)

except SQLAlchemyError:
    raise

app=FastAPI(
    title="Employee Department Management API",
    description="FastAPI with MySQL, Logging and Exception Handling",
    version="1.0.0"
)

@app.get("/",tags=["Application"])
def home():
    return {
        "message":"Employee Department Management API"
    }

@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=201,
    tags=["Employees"]
    )
def create_employee(request:EmployeeCreate):
    db=SessionLocal()
    try:
        employee=employee_service.create_employee(request,db)
        response=EmployeeResponse.model_validate(employee)
        return response
        
    finally:
        db.close()