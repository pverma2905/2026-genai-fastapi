from fastapi import APIRouter,Depends,Query
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.schemas.skill_schema import (SkillRequest,SkillResponse)
from app.controllers.skill_controller import (get_skill_controller,create_skill_controller)


router = APIRouter()

@router.get("/",response_model=list[SkillResponse])
def get_skill(db:Session=Depends(get_db)):
    return get_skill_controller(db)

@router.post("/")
def create_employee(skill:SkillRequest,db:Session=Depends(get_db)):
    return create_skill_controller(db,skill)