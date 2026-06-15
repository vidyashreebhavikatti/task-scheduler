from pydantic import BaseModel
from datetime import datetime

class JobCreate(BaseModel):
    name : str
    cron :str
    command :str

class JobResponse(BaseModel):
    id: int
    name: str
    cron: str
    command: str
    status: str
    created_time: datetime | None = None
    last_run: datetime | None = None
    next_run: datetime | None = None

    class Config:
        from_attributes = True



