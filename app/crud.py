
"""
CRUD operations for IntelliSlot scheduling API.
"""
import logging
from typing import Optional
from sqlalchemy.orm import Session
from datetime import datetime
from . import models

logger = logging.getLogger("intellislot.crud")

def create_candidate(db: Session, name: str, email: str) -> models.Candidate:
    """Create a new candidate in the database."""
    candidate = models.Candidate(name=name, email=email)
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    logger.info(f"Created candidate: {candidate}")
    return candidate

def create_interviewer(db: Session, name: str, email: str, max_load: int = 5) -> models.Interviewer:
    """Create a new interviewer in the database."""
    interviewer = models.Interviewer(name=name, email=email, max_load=max_load)
    db.add(interviewer)
    db.commit()
    db.refresh(interviewer)
    logger.info(f"Created interviewer: {interviewer}")
    return interviewer

def get_available_interviewer(db: Session) -> Optional[models.Interviewer]:
    """Return the first interviewer with available capacity."""
    for interviewer in db.query(models.Interviewer).all():
        current_load = db.query(models.Interview).filter(models.Interview.interviewer_id == interviewer.id).count()
        if current_load < interviewer.max_load:
            logger.info(f"Available interviewer found: {interviewer}")
            return interviewer
    logger.warning("No available interviewer found.")
    return None

def schedule_interview(
    db: Session, candidate_id: int, interviewer_id: int, scheduled_time: datetime
) -> Optional[models.Interview]:
    """Schedule an interview if interviewer has capacity."""
    interviewer = db.query(models.Interviewer).filter(models.Interviewer.id == interviewer_id).first()
    if not interviewer:
        logger.error(f"Interviewer {interviewer_id} not found.")
        return None
    current_load = db.query(models.Interview).filter(models.Interview.interviewer_id == interviewer_id).count()
    if current_load >= interviewer.max_load:
        logger.warning(f"Interviewer {interviewer_id} at max load.")
        return None
    interview = models.Interview(
        candidate_id=candidate_id,
        interviewer_id=interviewer_id,
        scheduled_time=scheduled_time
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)
    logger.info(f"Scheduled interview: {interview}")
    return interview
