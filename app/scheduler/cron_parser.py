from datetime import datetime, timedelta


def parse_cron(cron_expression: str):
    """
    Validate and split cron expression.

    Format:
    minute hour day month weekday

    Example:
    0 2 * * *
    """

    parts = cron_expression.split()

    if len(parts) != 5:
        raise ValueError(
            "Invalid cron expression"
        )

    minute, hour, day, month, weekday = parts

    return {
        "minute": minute,
        "hour": hour,
        "day": day,
        "month": month,
        "weekday": weekday
    }



def calculate_next_run(cron_expression: str):
    """
    Calculate next execution time.

    Currently supports:
    - fixed hour/minute jobs
    - daily execution

    Example:
    0 2 * * *
    """

    cron = parse_cron(cron_expression)

    now = datetime.utcnow()

    hour = int(cron["hour"])
    minute = int(cron["minute"])

    next_run = now.replace(
        hour=hour,
        minute=minute,
        second=0,
        microsecond=0
    )

    # If time already passed today,
    # schedule for tomorrow

    if next_run <= now:
        next_run += timedelta(days=1)

    return next_run