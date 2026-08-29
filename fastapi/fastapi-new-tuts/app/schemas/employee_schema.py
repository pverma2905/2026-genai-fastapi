from pydantic import BaseModel, Field, EmailStr
from app.schemas.common_schema import DepartmentEmployeeResponse

class EmployeeRequest(BaseModel):
    name:str = Field(...,min_length=3,max_length=50)
    email:EmailStr
    salary:float|int = Field(...,gt=0)



class EmployeeResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    department:DepartmentEmployeeResponse
    salary:float|int