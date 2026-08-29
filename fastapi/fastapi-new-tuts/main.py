from fastapi import FastAPI, HTTPException
from app.routes import app_router
import app.models
# from app.db.session import Base
# from app.db.database import engine

# Base.metadata.create_all(engine)

app = FastAPI(
    title="My First Tutorial"
)

app.include_router(app_router)

# @app.get("/", response_model=list[EmployeeResponse])
# def get_employees():
#     return employees

# @app.post("/employees")
# def create_employee(employee:EmployeeModel):
#     new_employee = {
#         "id":len(employees) + 1,
#         **employee.model_dump()
#     }

#     employees.append(new_employee)

#     return {
#         "message":"Employee Created",
#         "employees":new_employee
#     }

# @app.put("/employees/{employee_id}")
# def update_employee(employee_id:int, employee:EmployeeModel):
#     for emp in employees:
#         if emp["id"]==employee_id:
#             emp["name"]=employee.name
#             emp["email"]=employee.email
#             emp["department"]=employee.department
#             emp["salary"]=employee.salary

#             return {
#                 "message":"Employee Updated!",
#                 "employee":emp
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="Employee Not Found!"
#     )

# @app.delete("/employees/{employee_id}")
# def delete_employee(employee_id:int):
#     for index,emp in enumerate(employees):
#         if emp["id"]==employee_id:
#             del_emp = employees.pop(index)
#             return {
#                 "message":"Employee Deleted!",
#                 "emaployee":del_emp
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="Employee Not Found!"
#     )

# @app.get("/employees/search")
# def search_employees(department:str=None):
#     if department is None:
#         return employees
#     result=[]
#     for emp in employees:
#         if emp['department'].lower()==department.lower():
#             result.append(emp)
#     return result

