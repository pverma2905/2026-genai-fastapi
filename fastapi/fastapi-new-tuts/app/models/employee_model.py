from sqlalchemy import Column, Integer, String,ForeignKey

from app.db.session import Base
from sqlalchemy.orm import relationship
from app.models.associations import employee_skill

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True,index=True)
    name = Column(String)
    email = Column(String,unique=True)
    salary = Column(Integer)
    address = Column(String,nullable=True)
    
    department_id = Column(Integer,ForeignKey("departments.id"))

    department = relationship("Department",back_populates="employees")

    skills = relationship("Skill", secondary=employee_skill, back_populates="employees")