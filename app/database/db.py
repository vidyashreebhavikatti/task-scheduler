from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Database_url = "sqlite:///./data/scheduler.db"

engine = create_engine(Database_url,
                       connect_args = {
                           "check_same_thread":False}
                           )

session_local = sessionmaker(
    auto_commit = False,
    auto_flush = False,
    bind = engine
)

base = declarative_base

def get_db():
    db = session_local
    try:
        yield db
    finally:
        db.close()
