from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Ensure this matches your credentials
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:1234@localhost:5432/medical_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()