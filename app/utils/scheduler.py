
"""
Scheduling helper functions for IntelliSlot.
"""
import logging
from typing import List, Optional, Dict, Any

logger = logging.getLogger("intellislot.scheduler")

def find_common_slot(candidate_slots: List[str], interviewer_slots: List[str]) -> Optional[str]:
    """Return the first overlapping slot (ISO 8601 string) between candidate and interviewer slots, or None if no overlap."""
    candidate_set = set(candidate_slots)
    interviewer_set = set(interviewer_slots)
    common = candidate_set & interviewer_set
    if not common:
        logger.info("No common slot found.")
        return None
    slot = sorted(list(common))[0]
    logger.info(f"Common slot found: {slot}")
    return slot

def assign_slot(candidate: Any, interviewer: Any) -> Optional[Dict[str, Any]]:
    """Assign the first common slot between candidate and interviewer. Remove from interviewer.available_slots if assigned."""
    slot = find_common_slot(getattr(candidate, 'preferred_slots', []), getattr(interviewer, 'available_slots', []))
    if slot:
        if slot in interviewer.available_slots:
            interviewer.available_slots.remove(slot)
        logger.info(f"Assigned slot {slot} to candidate {candidate.id} and interviewer {interviewer.id}")
        return {"candidate_id": candidate.id, "interviewer_id": interviewer.id, "slot": slot}
    logger.warning(f"No slot assigned for candidate {getattr(candidate, 'id', None)} and interviewer {getattr(interviewer, 'id', None)}")
    return None

def cancel_slot(scheduled: Dict[str, Any], interviewer: Any) -> None:
    """Add the slot back to interviewer.available_slots when a scheduled interview is canceled."""
    slot = scheduled.get("slot")
    if slot and slot not in interviewer.available_slots:
        interviewer.available_slots.append(slot)
        logger.info(f"Slot {slot} returned to interviewer {getattr(interviewer, 'id', None)}")
