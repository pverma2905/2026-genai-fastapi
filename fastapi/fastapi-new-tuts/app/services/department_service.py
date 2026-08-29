from sqlalchemy.orm import Session, joinedload, selectinload
from app.models.department_model import  Department
from app.models.employee_model import Employee
from sqlalchemy import func

def create_department_service(db: Session,department_data:dict):
    department = Department(**department_data)
    db.add(department)
    db.commit()
    db.refresh(department)

    return {
        "message":"Department created successfully",
        "department":department
    }

def get_department_service(db: Session):
    # lazy loding
    # return db.query(Department).all() 

    # joined load
    # departments = (db.query(Department).options(joinedload(Department.employees)).all())

    # selectin load
    departments = (db.query(Department).options(selectinload(Department.employees)).all())
    
    return departments