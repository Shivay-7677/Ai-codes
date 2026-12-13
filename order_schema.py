from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional

class OrderCreate(BaseModel):
    order_reference: str = Field(min_length=2, max_length=150)
    order_amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    payment_method: str
    customer_id: int = Field(gt=0)
    status: str = "Active"

    @field_validator("order_reference")
    @classmethod
    def validate_reference(cls, value):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("order_reference must contain at least 2 characters")
        return value

    @field_validator("payment_method")
    @classmethod
    def validate_payment(cls, value):
        value = value.strip()
        if value not in {"Card", "UPI"}:
            raise ValueError("payment_method must be Card or UPI")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        if value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class OrderUpdate(BaseModel):
    order_reference: Optional[str] = Field(default=None, min_length=2, max_length=150)
    order_amount: Optional[Decimal] = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    payment_method: Optional[str] = None
    customer_id: Optional[int] = Field(default=None, gt=0)
    status: Optional[str] = None

    @field_validator("order_reference")
    @classmethod
    def validate_reference(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 2:
                raise ValueError("order_reference must contain at least 2 characters")
        return value

    @field_validator("payment_method")
    @classmethod
    def validate_payment(cls, value):
        if value is not None and value not in {"Card", "UPI"}:
            raise ValueError("payment_method must be Card or UPI")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        if value is not None and value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class OrderOut(BaseModel):
    order_id: int
    order_reference: str
    order_amount: Decimal
    payment_method: str
    customer_id: int
    status: str
    model_config = ConfigDict(from_attributes=True)

class OrderWithCustomer(OrderOut):
    customer: "CustomerOut"

from schemas.customer_schema import CustomerOut
OrderWithCustomer.model_rebuild()
