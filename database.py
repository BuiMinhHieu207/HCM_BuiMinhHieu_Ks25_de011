from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql/root:123456@localhost:3306/meeting_room_db"

engine = create_engine(SQL_DATABASE)

SQL_DATABASE(
    autocomit = False,
    autofull = False,
    bin = engine
)
Base = declarative_base

def get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()
