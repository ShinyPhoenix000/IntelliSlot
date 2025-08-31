from fastapi import APIRouter, HTTPException, status
from typing import List, Dict

# Mock Candidate and Interviewer models (define here for now)
class Candidate:
    def __init__(self, id, name, preferred_slots):
        self.id = id
        self.name = name
        self.preferred_slots = preferred_slots or []

class Interviewer:
    def __init__(self, id, name, available_slots):
        self.id = id
        self.name = name
        self.available_slots = available_slots or []

router = APIRouter(prefix="/schedule", tags=["schedule"])

# Mock DBs
candidates_db: List[Candidate] = [
    Candidate(1, "Alice", ["2025-09-01T10:00", "2025-09-01T11:00"]),
    Candidate(2, "Bob", ["2025-09-01T10:00", "2025-09-01T12:00"]),
]
interviewers_db: List[Interviewer] = [
    Interviewer(1, "Dr. Smith", ["2025-09-01T10:00", "2025-09-01T13:00"]),
    Interviewer(2, "Dr. Jones", ["2025-09-01T11:00", "2025-09-01T12:00"]),
]
scheduled_db: List[Dict] = []

@router.post("/assign")
def assign_slot(candidate_id: int, interviewer_id: int):
    candidate = next((c for c in candidates_db if c.id == candidate_id), None)
    interviewer = next((i for i in interviewers_db if i.id == interviewer_id), None)
    if not candidate or not interviewer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate or Interviewer not found")
    # Find overlapping slot
    overlap = set(candidate.preferred_slots) & set(interviewer.available_slots)
    if not overlap:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No common slots available.")
    scheduled_slot = sorted(list(overlap))[0]
    interviewer.available_slots.remove(scheduled_slot)
    scheduled = {"candidate_id": candidate_id, "interviewer_id": interviewer_id, "slot": scheduled_slot}
    scheduled_db.append(scheduled)
    return scheduled

@router.get("/all")
def get_all_scheduled():
    return scheduled_db

@router.delete("/cancel/{candidate_id}/{interviewer_id}")
def cancel_scheduled(candidate_id: int, interviewer_id: int):
    for s in scheduled_db:
        if s["candidate_id"] == candidate_id and s["interviewer_id"] == interviewer_id:
            # Free up slot
            slot = s["slot"]
            interviewer = next((i for i in interviewers_db if i.id == interviewer_id), None)
            if interviewer:
                interviewer.available_slots.append(slot)
            scheduled_db.remove(s)
            return {"message": "Interview canceled and slot freed."}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scheduled interview not found.")
