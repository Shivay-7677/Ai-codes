from fastapi import HTTPException
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, selectinload
from config.logger import logger
from models.department_model import Department
from models.employee_model import Employee
from schemas.department_schema import DepartmentCreate, DepartmentUpdate

def create_department(db: Session, payload: DepartmentCreate):
    department = Department(**payload.model_dump())
    try:
        db.add(department)
        db.commit()
        db.refresh(department)
        logger.info("Created department id=%s", department.department_id)
        return department
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Department name already exists")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while creating department")
        raise HTTPException(status_code=500, detail="Database operation failed")

def list_departments(db: Session):
    return db.query(Department).order_by(Department.department_id).all()

def get_department(db: Session, department_id: int):
    department = (
        db.query(Department)
        .options(selectinload(Department.employees))
        .filter(Department.department_id == department_id)
        .first()
    )
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")
    return department

def update_department(db: Session, department_id: int, payload: DepartmentUpdate):
    department = db.query(Department).filter_by(department_id=department_id).first()
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(department, key, value)
    try:
        db.commit()
        db.refresh(department)
        logger.info("Updated department id=%s", department_id)
        return department
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Department name already exists")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while updating department")
        raise HTTPException(status_code=500, detail="Database operation failed")

def delete_department(db: Session, department_id: int):
    department = db.query(Department).filter_by(department_id=department_id).first()
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")
    if db.query(Employee).filter_by(department_id=department_id).first():
        raise HTTPException(status_code=409, detail="Cannot delete a department that has employees")
    try:
        db.delete(department)
        db.commit()
        logger.info("Deleted department id=%s", department_id)
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while deleting department")
        raise HTTPException(status_code=500, detail="Database operation failed")
    return {"message": "Department deleted successfully"}

def department_summary(db: Session, department_id: int):
    if not db.query(Department).filter_by(department_id=department_id).first():
        raise HTTPException(status_code=404, detail="Department not found")
    result = db.query(
        func.count(Employee.employee_id),
        func.coalesce(func.sum(Employee.salary), 0),
        func.avg(Employee.salary),
        func.min(Employee.salary),
        func.max(Employee.salary),
    ).filter(Employee.department_id == department_id).one()
    return {
        "department_id": department_id,
        "count": result[0],
        "total": result[1],
        "average": result[2],
        "minimum": result[3],
        "maximum": result[4],
    }
