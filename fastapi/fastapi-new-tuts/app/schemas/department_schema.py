from pydantic import BaseModel
from app.schemas.common_schema import EmployeeDepartmentResponse

class DepartmentRequest(BaseModel):
    name:str

class DepartmentResponse(BaseModel):
    id: int
    name: str
    employees : list[EmployeeDepartmentResponse] = []