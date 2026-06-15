from sqlalchemy.orm import Session

from app.database.models import Job
from app.database.schemas import JobCreate


def create_job(db: Session, job: JobCreate):

    new_job = Job(
        name=job.name,
        cron=job.cron,
        command=job.command,
        status="ACTIVE"
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


def get_jobs(db: Session):

    return db.query(Job).all()


def get_job(db: Session, job_id: int):

    return (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )


def update_job_status(
        db: Session,
        job_id: int,
        status: str
):

    job = get_job(db, job_id)

    if job:
        job.status = status
        db.commit()
        db.refresh(job)

    return job


def delete_job(
        db: Session,
        job_id: int
):

    job = get_job(db, job_id)

    if job:
        db.delete(job)
        db.commit()

    return job

