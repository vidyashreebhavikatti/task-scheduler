from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.schemas import JobCreate, JobResponse
from app.jobs import crud

router = APIRouter(
    prefix = "/jobs",
    tags = ["Jobs"]
)

@router.post("/", response_model = JobResponse)
def create_job(
    job : JobCreate,
    db : Session = Depends(get_db)
):
    return crud.create_job(db, job)

@router.get("/", response_model=list[JobResponse])
def get_jobs(
    db: Session = Depends(get_db)
):
    return crud.get_jobs(db)


