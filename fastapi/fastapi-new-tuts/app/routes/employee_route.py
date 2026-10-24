from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.controllers.employee_controller import (
    get_employee_controller,
    create_employee_controller,
    update_employee_controller,
    delete_employee_controller,
    assign_employee_skills
)
from app.schemas.employee_schema import (
    EmployeeRequest,
    EmployeeResponse
)
from typing import Literal


router = APIRouter()


# GET ALL
@router.get("/", response_model=list[EmployeeResponse])
def get_employee(page:int=Query(1,ge=1), limit:int=Query(ge=1,le=100),
                 sort_by:Literal["id","name","salary"]="id",
                 order:Literal["asc","desc"]="asc",
                 department:str|None=None,
                 search:str|None=None,
    db: Session = Depends(get_db)
):
    return get_employee_controller(page,limit,sort_by,order,department,search,db)


# CREATE
@router.post("/", response_model=EmployeeResponse)
def create_employee(
    employee: EmployeeRequest,
    db: Session = Depends(get_db)
):
    return create_employee_controller(db, employee)


# UPDATE
@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeRequest,
    db: Session = Depends(get_db)
):
    result = update_employee_controller(
        db,
        employee_id,
        employee
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return result


# DELETE
@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    result = delete_employee_controller(
        db,
        employee_id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }


@router.post("/{employee_id}/skills/{skill_id}")
def assign_skill(employee_id: int,skill_id: int,db:Session=Depends(get_db)):
    employee = assign_employee_skills(db,employee_id,skill_id)

    if employee is None:
        raise  HTTPException(status_code=404,detail="Employee or skill not found")

    return {
        "message":"Skill Assigned Successfully !",
    }