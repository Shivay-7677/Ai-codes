from typing import Optional, List
from pydantic import BaseModel, ConfigDict, field_validator

class DepartmentBase(BaseModel):
    department_name: str
    description: Optional[str] = None
    status: str = "Active"

    @field_validator("department_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("department_name must contain at least 2 characters")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        value = value.strip().title()
        if value not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive")
        return value

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

    @field_validator("department_name")
    @classmethod
    def validate_name(cls, value):
        if value is not None:
            value = value.strip()
            if len(value) < 2:
                raise ValueError("department_name must contain at least 2 characters")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        if value is not None:
            value = value.strip().title()
            if value not in {"Active", "Inactive"}:
                raise ValueError("status must be Active or Inactive")
        return value

class DepartmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_id: int
    department_name: str
    description: Optional[str]
    status: str

class DepartmentWithEmployees(DepartmentOut):
    employees: List["EmployeeBrief"] = []

class EmployeeBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    employee_id: int
    employee_name: str
    salary: float
    city: str
    department_id: int
    status: str

DepartmentWithEmployees.model_rebuild()
