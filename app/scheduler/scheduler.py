import time
from datetime import datetime

from app.database.db import SessionLocal
from app.database.models import Job

from app.scheduler.cron_parser import calculate_next_run
from app.jobs.executor import execute_job


def run_scheduler():
    """
    Continuously checks database for jobs
    that need execution.
    """

    print("Scheduler started...")


    while True:

        db = SessionLocal()

        try:

            jobs = db.query(Job).all()

            current_time = datetime.utcnow()


            for job in jobs:

                # Check if job needs to run

                if job.next_run and job.next_run <= current_time:

                    print(
                        f"Executing job: {job.name}"
                    )


                    # Update status
                    job.status = "RUNNING"
                    db.commit()


                    # Execute command

                    result = execute_job(
                        job.command
                    )


                    # Update status after execution

                    if result["status"] == "SUCCESS":

                        job.status = "SUCCESS"

                    else:

                        job.status = "FAILED"


                    # Calculate next execution time

                    job.next_run = calculate_next_run(
                        job.cron
                    )


                    db.commit()


        except Exception as e:

            print(
                f"Scheduler error: {e}"
            )


        finally:

            db.close()


        # Check every 10 seconds

        time.sleep(10)