from fastapi import APIRouter, HTTPException, status
from typing import List, Optional
from pydantic import BaseModel

# Mock Interviewer model (since models/interviewer.py does not exist, define here for now)
class Interviewer(BaseModel):
    id: int
    name: str
    available_slots: Optional[List[str]] = None
    max_load: int = 5
    current_load: int = 0

router = APIRouter(prefix="/interviewers", tags=["interviewers"])

# In-memory mock DB
interviewers_db: List[Interviewer] = []

@router.post("/add", response_model=Interviewer)
def add_interviewer(interviewer: Interviewer):
    interviewers_db.append(interviewer)
    return interviewer

@router.get("/all", response_model=List[Interviewer])
def get_all_interviewers():
    return interviewers_db

@router.get("/{interviewer_id}", response_model=Interviewer)
def get_interviewer(interviewer_id: int):
    interviewer = next((i for i in interviewers_db if i.id == interviewer_id), None)
    if not interviewer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interviewer not found")
    return interviewer

@router.put("/{interviewer_id}/update-load", response_model=Interviewer)
def update_interviewer_load(interviewer_id: int, new_load: int):
    interviewer = next((i for i in interviewers_db if i.id == interviewer_id), None)
    if not interviewer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interviewer not found")
    interviewer.current_load = new_load
    return interviewer
