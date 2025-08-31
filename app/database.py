

"""
Database connection and session management for IntelliSlot.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from typing import Generator

SQLALCHEMY_DATABASE_URL = "sqlite:///./intellislot.db"

engine = create_engine(
	SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db() -> Generator[Session, None, None]:
	"""Yield a database session for FastAPI dependency injection."""
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()
