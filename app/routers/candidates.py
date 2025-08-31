from fastapi import APIRouter, HTTPException, status
from typing import List, Optional
from pydantic import BaseModel

# Mock Candidate model (since models/candidate.py does not exist, define here for now)
class Candidate(BaseModel):
    id: int
    name: str
    preferred_slots: Optional[List[str]] = None

router = APIRouter(prefix="/candidates", tags=["candidates"])

# In-memory mock DB
candidates_db: List[Candidate] = []

@router.post("/add", response_model=Candidate)
def add_candidate(candidate: Candidate):
    candidates_db.append(candidate)
    return candidate

@router.get("/all", response_model=List[Candidate])
def get_all_candidates():
    return candidates_db

@router.get("/{candidate_id}", response_model=Candidate)
def get_candidate(candidate_id: int):
    candidate = next((c for c in candidates_db if c.id == candidate_id), None)
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
    return candidate

@router.put("/{candidate_id}/update-slots", response_model=Candidate)
def update_candidate_slots(candidate_id: int, new_slots: List[str]):
    candidate = next((c for c in candidates_db if c.id == candidate_id), None)
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
    candidate.preferred_slots = new_slots
    return candidate
