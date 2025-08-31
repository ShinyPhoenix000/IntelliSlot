import pytest
from app.utils.helpers import assign_interviewer

def test_least_assigned():
    interviewers = {"A": 2, "B": 1, "C": 3}
    assert assign_interviewer(interviewers) == "B"

def test_tie_minimum_load():
    interviewers = {"A": 0, "B": 0, "C": 1}
    assert assign_interviewer(interviewers) == "A"

def test_single_interviewer():
    interviewers = {"X": 5}
    assert assign_interviewer(interviewers) == "X"
