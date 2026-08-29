from sqlalchemy.orm import Session
from app.services.employee_service import get_employee_service,create_employee_service, update_employee_service,delete_employee_service

def get_employee_controller(page:int,limit:int,sort_by:str,order:str,department:str,search:str,db:Session):
    return get_employee_service(page, limit,sort_by,order,department,search,db)

def create_employee_controller(db:Session, employee_data):
    return create_employee_service(db,employee_data.model_dump())

# UPDATE
def update_employee_controller(
    db: Session,
    employee_id: int,
    employee_data
):
    return update_employee_service(
        db,
        employee_id,
        employee_data.model_dump(exclude_unset=True)
    )


# DELETE
def delete_employee_controller(
    db: Session,
    employee_id: int
):
    return delete_employee_service(
        db,
        employee_id
    )