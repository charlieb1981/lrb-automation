import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import Base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///contractor_assist.db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db(engine_override=None):
    target_engine = engine_override or engine
    Base.metadata.create_all(bind=target_engine)

def get_session(engine_override=None):
    if engine_override:
        return sessionmaker(autocommit=False, autoflush=False, bind=engine_override)()
    return SessionLocal()
