from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload
from models.customer_model import Customer
from models.order_model import Order
from schemas.order_schema import OrderCreate, OrderUpdate
from config.logger import logger

def validate_customer_for_order(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(400, "customer_id does not exist")
    if customer.status != "Active":
        raise HTTPException(400, "New orders cannot be assigned to an inactive customer")
    return customer

def create_order(db: Session, data: OrderCreate):
    validate_customer_for_order(db, data.customer_id)
    order = Order(**data.model_dump())
    try:
        db.add(order)
        db.commit()
        db.refresh(order)
        logger.info("Created order id=%s", order.order_id)
        return order
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error creating order")
        raise HTTPException(500, "Database operation failed")

def get_orders(db: Session):
    return db.query(Order).all()

def get_order(db: Session, order_id: int):
    order = (
        db.query(Order)
        .options(joinedload(Order.customer))
        .filter(Order.order_id == order_id)
        .first()
    )
    if not order:
        raise HTTPException(404, "Order not found")
    return order

def update_order(db: Session, order_id: int, data: OrderUpdate):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    if not order:
        raise HTTPException(404, "Order not found")

    changes = data.model_dump(exclude_unset=True)
    if "customer_id" in changes and changes["customer_id"] is not None:
        validate_customer_for_order(db, changes["customer_id"])

    for key, value in changes.items():
        setattr(order, key, value)
    try:
        db.commit()
        db.refresh(order)
        logger.info("Updated order id=%s", order_id)
        return order
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error updating order")
        raise HTTPException(500, "Database operation failed")

def delete_order(db: Session, order_id: int):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    if not order:
        raise HTTPException(404, "Order not found")
    try:
        db.delete(order)
        db.commit()
        logger.info("Deleted order id=%s", order_id)
        return {"message": "Order deleted successfully"}
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error deleting order")
        raise HTTPException(500, "Database operation failed")

def search_orders(db: Session, min_amount: float, max_amount: float):
    return (
        db.query(Order)
        .filter(Order.order_amount >= min_amount, Order.order_amount <= max_amount)
        .all()
    )

def filter_orders(db: Session, customer_id: int | None, status: str | None):
    query = db.query(Order)
    if customer_id is not None:
        query = query.filter(Order.customer_id == customer_id)
    if status is not None:
        query = query.filter(Order.status == status)
    return query.all()

def top_orders(db: Session, limit: int):
    return (
        db.query(Order)
        .order_by(Order.order_amount.desc(), Order.order_id.asc())
        .limit(limit)
        .all()
    )
