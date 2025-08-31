
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Candidate Schemas
class CandidateBase(BaseModel):
    name: str
    email: str
    skills: Optional[List[str]] = None

class CandidateCreate(CandidateBase):
    pass

class Candidate(CandidateBase):
    id: int

    class Config:
        orm_mode = True

# Interviewer Schemas
class InterviewerBase(BaseModel):
    name: str
    email: str
    max_interviews_per_day: Optional[int] = 5

class InterviewerCreate(InterviewerBase):
    pass

class Interviewer(InterviewerBase):
    id: int
    assigned_interviews: Optional[List[int]] = None

    class Config:
        orm_mode = True

# Interview Schemas
class InterviewBase(BaseModel):
    candidate_id: int
    interviewer_id: int
    scheduled_time: datetime

class InterviewCreate(InterviewBase):
    pass

class Interview(InterviewBase):
    id: int

    class Config:
        orm_mode = True
