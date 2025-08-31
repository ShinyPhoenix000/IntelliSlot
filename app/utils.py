
"""
Utility functions for IntelliSlot scheduling logic.
"""
import logging
from datetime import datetime, timedelta
from typing import List, Any, Optional

logger = logging.getLogger("intellislot.utils")

def is_conflict(scheduled_time: datetime, existing_interviews: List[Any]) -> bool:
    """Check if scheduled_time overlaps with any existing interview (1 hour duration)."""
    for interview in existing_interviews:
        start = interview.scheduled_time
        end = start + timedelta(hours=1)
        if start <= scheduled_time < end or scheduled_time <= start < scheduled_time + timedelta(hours=1):
            logger.info(f"Conflict detected for time {scheduled_time}")
            return True
    return False

def get_next_available_slot(
    interviewer: Any, existing_interviews: List[Any], preferred_time: datetime
) -> Optional[datetime]:
    """Find the next available 1-hour slot for the interviewer that does not conflict and does not exceed max interviews per day."""
    day_start = preferred_time.replace(hour=0, minute=0, second=0, microsecond=0)
    day_end = day_start + timedelta(days=1)
    interviews_today = [iv for iv in existing_interviews if day_start <= iv.scheduled_time < day_end]
    if len(interviews_today) >= getattr(interviewer, 'max_interviews_per_day', 5):
        logger.warning(f"Interviewer {getattr(interviewer, 'id', None)} at max interviews per day.")
        return None
    if not is_conflict(preferred_time, existing_interviews):
        return preferred_time
    slot = preferred_time.replace(minute=0, second=0, microsecond=0)
    while slot < day_end:
        if not is_conflict(slot, existing_interviews):
            return slot
        slot += timedelta(hours=1)
    logger.warning(f"No available slot found for interviewer {getattr(interviewer, 'id', None)} on {preferred_time.date()}.")
    return None

def balance_load(interviewers: List[Any]) -> Optional[Any]:
    """Return the interviewer with the least assigned interviews. If tie, pick the one with lowest id."""
    if not interviewers:
        return None
    sorted_interviewers = sorted(
        interviewers,
        key=lambda i: (len(getattr(i, 'assigned_interviews', []) or []), getattr(i, 'id', 0))
    )
    return sorted_interviewers[0]
