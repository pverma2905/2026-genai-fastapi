from sqlalchemy.orm import Session
from app.models.skill_model import  Skill

def create_skill_service(db: Session,skill_data:dict):
    skill = Skill(**skill_data)
    db.add(skill)
    db.commit()
    db.refresh(skill)

    return {
        "message":"Skill created successfully",
        "skill":skill
    }

def get_skill_service(db: Session):
    return db.query(Skill).all()