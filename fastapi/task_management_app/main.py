from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.router import tasks_routes
from src.user.router import user_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="My FastAPI Application")
app.include_router(tasks_routes)
app.include_router(user_routes)