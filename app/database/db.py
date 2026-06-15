from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

BASE_DIR = "/Users/varunkumarbhavikatti/my_stuff/task-scheduler"

DATABASE_URL = f"sqlite:///{BASE_DIR}/data/scheduler.db"

# Database_url = "sqlite:///./data/scheduler.db"

engine = create_engine(DATABASE_URL,
                       connect_args = {
                           "check_same_thread":False}
                           )

session_local = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind = engine
)

Base = declarative_base()

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()
