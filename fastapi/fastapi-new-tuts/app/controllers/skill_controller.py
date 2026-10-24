from sqlalchemy.orm import Session
from app.services.skill_service import (create_skill_service,get_skill_service,assign_employee_skills_service)

def get_skill_controller(db:Session):
    return get_skill_service(db)

def create_skill_controller(db:Session,skill_data):
    return create_skill_service(db,skill_data.model_dump())

def assign_employee_skills(db:Session,employee_id:int,skill_id:int):
    return  (db,employee_id,skill_id)