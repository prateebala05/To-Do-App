from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import Settings
Settings = Settings()

engine = create_engine(Settings.DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()