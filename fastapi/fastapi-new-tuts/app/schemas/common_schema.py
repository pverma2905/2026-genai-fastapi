from pydantic import BaseModel,EmailStr

class DepartmentEmployeeResponse(BaseModel):
    name:str


class EmployeeDepartmentResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    salary:float|int