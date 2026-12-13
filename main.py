from decimal import Decimal
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from config.database import Base, engine, get_db
from config.logger import logger
from models import Customer, Order
from schemas.customer_schema import CustomerCreate, CustomerUpdate, CustomerOut, CustomerWithOrders
from schemas.order_schema import OrderCreate, OrderUpdate, OrderOut, OrderWithCustomer
from services import customer_service, order_service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer and Order Management API", version="1.0.0")

# Customer endpoints
@app.post("/customers", response_model=CustomerOut, status_code=201)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    return customer_service.create_customer(db, payload)

@app.get("/customers", response_model=list[CustomerOut])
def read_customers(db: Session = Depends(get_db)):
    return customer_service.get_customers(db)

@app.get("/customers/{customer_id}", response_model=CustomerWithOrders)
def read_customer(customer_id: int, db: Session = Depends(get_db)):
    return customer_service.get_customer(db, customer_id)

@app.put("/customers/{customer_id}", response_model=CustomerOut)
def edit_customer(customer_id: int, payload: CustomerUpdate, db: Session = Depends(get_db)):
    return customer_service.update_customer(db, customer_id, payload)

@app.delete("/customers/{customer_id}")
def remove_customer(customer_id: int, db: Session = Depends(get_db)):
    return customer_service.delete_customer(db, customer_id)

# Static order routes must be declared before /orders/{order_id}
@app.get("/orders/search", response_model=list[OrderOut])
def search_orders(
    min_amount: Decimal = Query(ge=0),
    max_amount: Decimal = Query(gt=0),
    db: Session = Depends(get_db),
):
    if min_amount > max_amount:
        raise HTTPException(400, "min_amount cannot exceed max_amount")
    return order_service.search_orders(db, min_amount, max_amount)

@app.get("/orders/filter", response_model=list[OrderOut])
def filter_orders(
    customer_id: int | None = Query(default=None, gt=0),
    status: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    if status is not None and status not in {"Active", "Inactive"}:
        raise HTTPException(400, "status must be Active or Inactive")
    return order_service.filter_orders(db, customer_id, status)

@app.get("/orders/top", response_model=list[OrderOut])
def get_top_orders(
    limit: int = Query(default=3, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return order_service.top_orders(db, limit)

# Remaining order endpoints
@app.post("/orders", response_model=OrderOut, status_code=201)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    return order_service.create_order(db, payload)

@app.get("/orders", response_model=list[OrderOut])
def read_orders(db: Session = Depends(get_db)):
    return order_service.get_orders(db)

@app.get("/orders/{order_id}", response_model=OrderWithCustomer)
def read_order(order_id: int, db: Session = Depends(get_db)):
    return order_service.get_order(db, order_id)

@app.put("/orders/{order_id}", response_model=OrderOut)
def edit_order(order_id: int, payload: OrderUpdate, db: Session = Depends(get_db)):
    return order_service.update_order(db, order_id, payload)

@app.delete("/orders/{order_id}")
def remove_order(order_id: int, db: Session = Depends(get_db)):
    return order_service.delete_order(db, order_id)

@app.get("/customers/{customer_id}/summary")
def read_customer_summary(customer_id: int, db: Session = Depends(get_db)):
    return customer_service.customer_summary(db, customer_id)

@app.get("/")
def health_check():
    return {"message": "Customer Order Management API is running"}
