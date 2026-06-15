from sqlalchemy.orm import Session

from app.jobs import crud
from app.database.schemas import JobCreate


def create_new_job(
    db: Session,
    job: JobCreate
):
    """
    Handles job creation business logic.
    """

    # Validate cron expression
    if not job.cron:
        raise ValueError(
            "Cron expression is required"
        )

    # Validate command
    if not job.command:
        raise ValueError(
            "Command is required"
        )

    # Call CRUD layer to save job
    created_job = crud.create_job(
        db,
        job
    )

    # Future enhancements:
    #
    # 1. Calculate next execution time
    # created_job.next_run = calculate_next_run(job.cron)
    #
    # 2. Push job into Redis queue
    # queue_job(created_job)
    #
    # 3. Send notification
    # send_job_created_alert(created_job)

    return created_job



def get_all_jobs(
    db: Session
):
    """
    Returns all jobs.
    """

    return crud.get_jobs(db)



def get_job(
    db: Session,
    job_id: int
):
    """
    Returns a job by ID.
    """

    job = crud.get_job(
        db,
        job_id
    )

    if not job:
        raise ValueError(
            "Job not found"
        )

    return job



def update_job_status(
    db: Session,
    job_id: int,
    status: str
):
    """
    Updates job status.
    """

    allowed_status = [
        "ACTIVE",
        "RUNNING",
        "FAILED",
        "SUCCESS",
        "PAUSED"
    ]

    if status not in allowed_status:
        raise ValueError(
            "Invalid job status"
        )

    return crud.update_job_status(
        db,
        job_id,
        status
    )



def delete_job(
    db: Session,
    job_id: int
):
    """
    Deletes a job.
    """

    job = crud.get_job(
        db,
        job_id
    )

    if not job:
        raise ValueError(
            "Job not found"
        )

    return crud.delete_job(
        db,
        job_id
    )