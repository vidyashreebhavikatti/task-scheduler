import subprocess
from datetime import datetime


def execute_job(command: str):
    """
    Execute a job command and return result.
    """

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            return {
                "status": "SUCCESS",
                "output": result.stdout,
                "time": datetime.utcnow()
            }

        else:
            return {
                "status": "FAILED",
                "error": result.stderr,
                "time": datetime.utcnow()
            }

    except Exception as e:
        return {
            "status": "FAILED",
            "error": str(e),
            "time": datetime.utcnow()
        }