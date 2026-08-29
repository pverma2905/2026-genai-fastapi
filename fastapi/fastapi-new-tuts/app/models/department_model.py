from sqlalchemy import Column,Integer,String

from app.db.session import Base
from sqlalchemy.orm import relationship

class Department(Base):
    __tablename__="departments"

    id= Column(Integer,primary_key=True,index=True)
    name = Column(String,unique=True)

    employees = relationship("Employee", back_populates="department",cascade="all ,delete")

