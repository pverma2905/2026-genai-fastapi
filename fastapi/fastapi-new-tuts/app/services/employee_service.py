from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.employee_model import Employee

#http://127.0.0.1:8000/employee/?page=1&limit=2

# def get_employee_service(db):
#     employee = db.query(Employee).all()
#     return employee

def get_employee_service(page:int,limit:int,sort_by:str,order:str,department:str,search:str,db):
    skip = (page-1)*limit
    query = db.query(Employee)
    sort_by = getattr(Employee,sort_by)
    if order == "desc":
        query = query.order_by(sort_by.desc())
    else:
        query = query.order_by(sort_by.asc())

    if department:
        query = query.filter(func.lower(Employee.department_id)==department.lower())

    if search:
        query = query.filter(Employee.name.ilike(f"%{search}%"))
   # employee = db.query(Employee).all()
    employee = (query.offset(skip).limit(limit).all())
    return employee


def create_employee_service(db:Session, employee_data:dict):
    new_employee = Employee(**employee_data)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


# UPDATE
def update_employee_service(
    db: Session,
    employee_id: int,
    employee_data: dict
):
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if employee:
        employee.name = employee_data["name"]
        employee.email = employee_data["email"]
        employee.department = employee_data["department"]

        db.commit()
        db.refresh(employee)

    return employee
    return employee


# DELETE
def delete_employee_service(
    db: Session,
    employee_id: int
):
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        return None

    db.delete(employee)
    db.commit()

    return employee


def assign_employee_skills_service(db:Session,employee_id:int,skill_id:int):
    employee = (db.query(Employee).filter(Employee.id == employee_id).first())

    if not employee:
        return None

    skill = (db.query(Skill).filter(Skill.id == skill_id).first())

    if not skill:
        return None

    if skill not in employee.skills:
        employee.skills.append(skill)

    db.commit()
    db.refresh(employee)

    return employee
