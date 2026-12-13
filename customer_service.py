from fastapi import HTTPException
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, selectinload
from models.customer_model import Customer
from models.order_model import Order
from schemas.customer_schema import CustomerCreate, CustomerUpdate
from config.logger import logger

def create_customer(db: Session, data: CustomerCreate):
    customer = Customer(**data.model_dump())
    try:
        db.add(customer)
        db.commit()
        db.refresh(customer)
        logger.info("Created customer id=%s", customer.customer_id)
        return customer
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "customer_name already exists")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error creating customer")
        raise HTTPException(500, "Database operation failed")

def get_customers(db: Session):
    return db.query(Customer).all()

def get_customer(db: Session, customer_id: int):
    customer = (
        db.query(Customer)
        .options(selectinload(Customer.orders))
        .filter(Customer.customer_id == customer_id)
        .first()
    )
    if not customer:
        raise HTTPException(404, "Customer not found")
    return customer

def update_customer(db: Session, customer_id: int, data: CustomerUpdate):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(404, "Customer not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        if value is not None or key == "description":
            setattr(customer, key, value)
    try:
        db.commit()
        db.refresh(customer)
        logger.info("Updated customer id=%s", customer_id)
        return customer
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "customer_name already exists")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error updating customer")
        raise HTTPException(500, "Database operation failed")

def delete_customer(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(404, "Customer not found")
    if db.query(Order).filter(Order.customer_id == customer_id).first():
        raise HTTPException(409, "Cannot delete a customer that has orders")
    try:
        db.delete(customer)
        db.commit()
        logger.info("Deleted customer id=%s", customer_id)
        return {"message": "Customer deleted successfully"}
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error deleting customer")
        raise HTTPException(500, "Database operation failed")

def customer_summary(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(404, "Customer not found")

    count, total, average, minimum, maximum = (
        db.query(
            func.count(Order.order_id),
            func.coalesce(func.sum(Order.order_amount), 0),
            func.avg(Order.order_amount),
            func.min(Order.order_amount),
            func.max(Order.order_amount),
        )
        .filter(Order.customer_id == customer_id)
        .one()
    )
    return {
        "customer_id": customer_id,
        "count": count,
        "total": float(total),
        "average": float(average) if average is not None else None,
        "minimum": float(minimum) if minimum is not None else None,
        "maximum": float(maximum) if maximum is not None else None,
    }
