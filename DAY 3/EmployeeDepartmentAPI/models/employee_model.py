from sqlalchemy import (Column,Integer,String,Numeric)
from sqlalchemy.orm import relationship
from config.database import Base

class Employee(Base):
    __tablename__= "employee"
    id = Column(
        Integer,
        primary_key=True,
        index=True
    
    )
    employee_name = Column(
        String(100),
        nullable = False
    )
    
    email = Column(
        String(100),
        nullable = False
    )

    
    salary = Column(
        Numeric(12,2),
        nullable = False
    )



    City = Column(
        String(100),
        nullable = False
    )

    departments = relationship(
        "Department",
        back_populates="employee",
        cascade="all,delete-orphan"
    )