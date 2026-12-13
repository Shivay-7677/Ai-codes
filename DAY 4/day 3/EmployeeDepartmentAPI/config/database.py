from sqlalchemy import create_engine,URL
from sqlalchemy.orm import (sessionmaker , declarative_base)

from config.settings import(
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)

DATABASE_URL = URL.create(
    drivername = "mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host= DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
engine =create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False,
    autocommit = False

)
#base class for models

Base = declarative_base()

#provide database session
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()       