from fastapi import FastAPI
from database import engine, Base
from models import task
from routers import tasks

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(tasks.router)