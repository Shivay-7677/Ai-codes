from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional

class CustomerCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    description: Optional[str] = Field(default=None, max_length=255)
    status: str = "Active"

    @field_validator("customer_name")
    @classmethod
    def strip_name(cls, value):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("customer_name must contain at least 2 characters")
        return value

    @field_validator("status")
    @classmethod
    def valid_status(cls, value):
        if value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class CustomerUpdate(BaseModel):
    customer_name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    description: Optional[str] = Field(default=None, max_length=255)
    status: Optional[str] = None

    @field_validator("customer_name")
    @classmethod
    def strip_name(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 2:
                raise ValueError("customer_name must contain at least 2 characters")
        return value

    @field_validator("status")
    @classmethod
    def valid_status(cls, value):
        if value is not None and value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class CustomerOut(BaseModel):
    customer_id: int
    customer_name: str
    description: Optional[str]
    status: str
    model_config = ConfigDict(from_attributes=True)

class CustomerWithOrders(CustomerOut):
    orders: list["OrderOut"] = []

from schemas.order_schema import OrderOut
CustomerWithOrders.model_rebuild()
