from sqlalchemy import create_engine
from sqlalchemy import declarative_base,sessionmaker
from config.settings import settings

DATABASE_URL = (
    f"mysql+mysql://{settings.DB_USER}:{settings.DB_PASSWORD}"
    F"@{settings.DB_HOST}:{settings.DB:PORT}/{settings.DB_NAME}"
)

engine = create_engine(DATABASE_URL,pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False ,autoflush = False ,bind = engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    
