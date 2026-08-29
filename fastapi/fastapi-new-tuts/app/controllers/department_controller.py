from sqlalchemy.orm import Session
from app.services.department_service import (get_department_service,create_department_service)

def get_department_controller(db:Session):
    return get_department_service(db)

def create_department_controller(db:Session,department_data):
    return create_department_service(db,department_data.model_dump())