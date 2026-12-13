from sqlalchemy import(
    Column,
    Integer,
    String,
    ForeignKey
)
 
from sqlalchemy.orm import relationship
from config.database import Base
 
class Department(Base):
    __tablename__="departments"
 
    department_id=Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
 
    department_name=Column(
        String(100),
        nullable=False
    )
 
    location=Column(
        String(100),
        nullable=False
    )
 
    employee_id=Column(
        Integer,
        ForeignKey("employees.employee_id"),
        nullable=False
    )

    employee = relationship(
        "Employee",
        back_populates="department"
    )
 


