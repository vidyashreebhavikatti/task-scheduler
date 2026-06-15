from fastapi import FastAPI
from .database.db import engine, Base
from .jobs.routes import router
from .jobs.models import Job

app = FastAPI(title = "Task scheduler")

#create databse tables
Base.metadata.create_all(bind = engine)

#register APIs
app.include_router(router)

@app.get("/")
def home():
    return "scheduler is running"