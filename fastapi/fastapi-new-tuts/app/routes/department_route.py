from fastapi import APIRouter,Depends
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.controllers.department_controller import (get_department_controller,create_department_controller)
from app.schemas.department_schema import (DepartmentResponse,DepartmentRequest)


router = APIRouter()

@router.get("/",response_model=list[DepartmentResponse])
async def get_department(db:Session=Depends(get_db)):
    return get_department_controller(db)

@router.post("/")
async def create_department(department:DepartmentRequest,db:Session=Depends(get_db)):
    return create_department_controller(db,department)