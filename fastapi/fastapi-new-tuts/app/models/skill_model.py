from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.session import Base
from app.models.associations import employee_skill


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True,index=True)
    name = Column(String,unique=True)

    employees=relationship("Employee",secondary=employee_skill,back_populates="skills")