from fastapi import APIRouter, HTTPException, status
from datetime import datetime
from typing import List
from dataclasses import dataclass

from ..models import Interview, Interviewer, Candidate
from .. import utils

router = APIRouter(prefix="/interviews", tags=["interviews"])

# Mock DBs
mock_interviewers = [
    Interviewer(id=1, name="Alice", email="alice@example.com", max_load=5),
    Interviewer(id=2, name="Bob", email="bob@example.com", max_load=5),
]
mock_candidates = [
    Candidate(id=1, name="Charlie", email="charlie@example.com"),
    Candidate(id=2, name="Dana", email="dana@example.com"),
]
mock_interviews: List[Interview] = []

@router.post("/schedule")
def schedule_interview(candidate_id: int, interviewer_id: int, preferred_time: datetime):
    interviewer = next((i for i in mock_interviewers if i.id == interviewer_id), None)
    candidate = next((c for c in mock_candidates if c.id == candidate_id), None)
    if not interviewer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interviewer not found")
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
    existing_interviews = [iv for iv in mock_interviews if iv.interviewer_id == interviewer_id]
    slot = utils.get_next_available_slot(interviewer, existing_interviews, preferred_time)
    if not slot:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No available slot for interviewer")
    # Check for conflict just in case
    if utils.is_conflict(slot, existing_interviews):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Time slot conflict")
    new_interview = Interview(
        id=len(mock_interviews) + 1,
        candidate_id=candidate_id,
        interviewer_id=interviewer_id,
        scheduled_time=slot
    )
    mock_interviews.append(new_interview)
    return new_interview

@router.get("/all")
def get_all_interviews():
    return mock_interviews
