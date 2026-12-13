from pydantic import BaseModel, Field, ConfigDict
 
class DepartmentBase(BaseModel):
    department_name:str=Field(
        min_length=2,
        max_length=100
    )
 
    loaction:str=Field(
        min_length=2,
        max_lenghth=100
    )
 
class DepartmentCreate(DepartmentBase):
    employee_id:int=Field(gt=0)
 
class DepartmentResponse(DepartmentCreate):
    department_id:int
 
    model_config=ConfigDict(
        from_attributes=True
    )
 