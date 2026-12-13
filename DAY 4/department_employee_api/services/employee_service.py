from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload
from models.department_model import Department
from models.employee_model import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate

def _check_department(db: Session, department_id: int):
    department = db.query(Department).filter_by(department_id=department_id).first()
    if not department:
        raise HTTPException(status_code=400, detail="Department does not exist")
    if department.status != "Active":
        raise HTTPException(status_code=400, detail="Cannot assign employee to an inactive department")

def create_employee(db: Session, payload: EmployeeCreate):
    _check_department(db, payload.department_id)
    employee = Employee(**payload.model_dump())
    try:
        db.add(employee)
        db.commit()
        db.refresh(employee)
        return employee
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database operation failed")

def list_employees(db: Session):
    return db.query(Employee).order_by(Employee.employee_id).all()

def get_employee(db: Session, employee_id: int):
    employee = (
        db.query(Employee)
        .options(joinedload(Employee.department))
        .filter(Employee.employee_id == employee_id)
        .first()
    )
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

def update_employee(db: Session, employee_id: int, payload: EmployeeUpdate):
    employee = db.query(Employee).filter_by(employee_id=employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    changes = payload.model_dump(exclude_unset=True)
    if "department_id" in changes and changes["department_id"] is not None:
        _check_department(db, changes["department_id"])
    for key, value in changes.items():
        setattr(employee, key, value)
    try:
        db.commit()
        db.refresh(employee)
        return employee
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database operation failed")

def delete_employee(db: Session, employee_id: int):
    employee = db.query(Employee).filter_by(employee_id=employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    try:
        db.delete(employee)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database operation failed")
    return {"message": "Employee deleted successfully"}

def search_salary(db: Session, min_amount, max_amount):
    if min_amount > max_amount:
        raise HTTPException(status_code=400, detail="min_amount cannot exceed max_amount")
    return (
        db.query(Employee)
        .filter(Employee.salary >= min_amount, Employee.salary <= max_amount)
        .order_by(Employee.employee_id)
        .all()
    )

def filter_employees(db: Session, department_id=None, status=None):
    query = db.query(Employee)
    if department_id is not None:
        query = query.filter(Employee.department_id == department_id)
    if status is not None:
        query = query.filter(Employee.status == status)
    return query.order_by(Employee.employee_id).all()

def top_employees(db: Session, limit: int):
    return (
        db.query(Employee)
        .order_by(Employee.salary.desc(), Employee.employee_id.asc())
        .limit(limit)
        .all()
    )
