from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base, engine, SessionLocal
from schemas.employee_schema import(EmployeeCreate,EmployeeBase,EmployeeResponse)
 
from schemas.department_schema import(DepartmentCreate,DepartmentResponse)
from services import employee_service, department_service

Base.metadata.create_all(bind=engine)
 
app=FastAPI(
    title="Employee Department ManagementAPI",
    description="FastAPI with Mysql, Logging and Exception Handling",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message": "Employee Department Management API"
    }

 

      