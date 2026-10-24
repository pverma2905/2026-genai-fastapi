from fastapi import APIRouter
from app.routes.employee_route import router as employee_router
from app.routes.department_route import router as department_router
from app.routes.skill_route import router as skill_router

app_router = APIRouter()

app_router.include_router(employee_router,prefix="/employee",tags=["employee"])

app_router.include_router(department_router,prefix="/department",tags=["department"])

app_router.include_router(skill_router,prefix="/skill",tags=["skill"])