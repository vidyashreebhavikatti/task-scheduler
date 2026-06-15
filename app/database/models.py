from sqlalchemy import Column, Integer, String, DateTime
from app.database.db import Base
from datetime import datetime

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer,primary_key = True, index = True)
    name = Column(String)
    cron = Column(String)
    command = Column(String)
    status = Column(String, default = "ACTIVE")
    created_time = Column(DateTime)
    last_run = Column(DateTime)
    next_run = Column(DateTime)