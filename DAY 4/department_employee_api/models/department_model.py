from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from config.database import Base

class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    department_name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)
    status = Column(String(20), nullable=False, default="Active")

    employees = relationship(
        "Employee", back_populates="department", cascade="all, delete-orphan"
    )
