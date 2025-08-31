

"""
SQLAlchemy ORM models for IntelliSlot database tables.
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Candidate(Base):
    """Database model for a candidate."""
    __tablename__ = "candidates"
    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String, nullable=False)
    email: str = Column(String, unique=True, nullable=False)
    interviews = relationship("Interview", back_populates="candidate")

class Interviewer(Base):
    """Database model for an interviewer."""
    __tablename__ = "interviewers"
    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String, nullable=False)
    email: str = Column(String, unique=True, nullable=False)
    max_load: int = Column(Integer, default=5, nullable=False)
    interviews = relationship("Interview", back_populates="interviewer")

class Interview(Base):
    """Database model for an interview."""
    __tablename__ = "interviews"
    id: int = Column(Integer, primary_key=True, index=True)
    candidate_id: int = Column(Integer, ForeignKey("candidates.id"), nullable=False)
    interviewer_id: int = Column(Integer, ForeignKey("interviewers.id"), nullable=False)
    scheduled_time: DateTime = Column(DateTime, nullable=False)

    candidate = relationship("Candidate", back_populates="interviews")
    interviewer = relationship("Interviewer", back_populates="interviews")
