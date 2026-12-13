from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from models.employee_model import Employee
from schemas.employee_schema import (EmployeeCreate,EmployeeBase)



def create_employee(request:EmployeeCreate,db:Session):
    existing_employee=db.query(Employee).filter(Employee.email==request.email).first()
    
    employee=Employee(
            employee_name=request.employee_name,
            email=request.email,
            salary=request.salary,
            city=request.city
        )

    db.add(employee)
    db.commit()
    db.refresh(employee)
    employee.departments

    return employee

    # except IntegrityError:
    #     db.rollback()

    #     raise HTTPException(
    #         status_code=409,
    #         detail="Employee data already exists or conflicts"
    #     )

    # except SQLAlchemyError:
    #     db.rollback()

    #     raise HTTPException(
    #         status_code=500,
    #         detail="Unable to create employee"
    #     )