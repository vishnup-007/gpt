from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm  import sessionmaker


DATABASE_URL = "postgresql://dbuser:dbpassword@localhost:5433/localgpt"

engine = create_engine(DATABASE_URL)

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