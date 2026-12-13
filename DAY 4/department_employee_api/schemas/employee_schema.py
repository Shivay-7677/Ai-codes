from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, field_validator, Field

class EmployeeBase(BaseModel):
    employee_name: str
    salary: Decimal
    city: str
    department_id: int
    status: str = "Active"

    @field_validator("employee_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("employee_name must contain at least 2 characters")
        return value

    @field_validator("salary")
    @classmethod
    def validate_salary(cls, value):
        if value <= 0:
            raise ValueError("salary must be greater than zero")
        return value

    @field_validator("city")
    @classmethod
    def validate_city(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("city must not be blank")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        value = value.strip().title()
        if value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    employee_name: Optional[str] = None
    salary: Optional[Decimal] = None
    city: Optional[str] = None
    department_id: Optional[int] = None
    status: Optional[str] = None

    @field_validator("employee_name")
    @classmethod
    def validate_name(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 2:
                raise ValueError("employee_name must contain at least 2 characters")
        return value

    @field_validator("salary")
    @classmethod
    def validate_salary(cls, value):
        if value is not None and value <= 0:
            raise ValueError("salary must be greater than zero")
        return value

    @field_validator("city")
    @classmethod
    def validate_city(cls, value):
        if value is not None:
            value = value.strip()
            if not value:
                raise ValueError("city must not be blank")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        if value is not None:
            value = value.strip().title()
            if value not in {"Active", "Inactive"}:
                raise ValueError("status must be Active or Inactive")
        return value

class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    employee_id: int
    employee_name: str
    salary: Decimal
    city: str
    department_id: int
    status: str

class DepartmentBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_id: int
    department_name: str
    status: str

class EmployeeWithDepartment(EmployeeOut):
    department: DepartmentBrief

class DepartmentSummary(BaseModel):
    department_id: int
    count: int
    total: Decimal
    average: Optional[Decimal]
    minimum: Optional[Decimal]
    maximum: Optional[Decimal]

class SalaryRangeQuery(BaseModel):
    min_amount: Decimal = Field(ge=0)
    max_amount: Decimal = Field(gt=0)
