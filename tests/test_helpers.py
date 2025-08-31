import pytest
from datetime import datetime
from app.utils.helpers import check_time_conflict


def test_overlap():
    start1 = datetime.fromisoformat("2025-09-01T10:00:00")
    end1 = datetime.fromisoformat("2025-09-01T11:00:00")
    start2 = datetime.fromisoformat("2025-09-01T10:30:00")
    end2 = datetime.fromisoformat("2025-09-01T11:30:00")
    assert check_time_conflict(start1, end1, start2, end2) is True

def test_no_overlap():
    start1 = datetime.fromisoformat("2025-09-01T09:00:00")
    end1 = datetime.fromisoformat("2025-09-01T10:00:00")
    start2 = datetime.fromisoformat("2025-09-01T10:00:00")
    end2 = datetime.fromisoformat("2025-09-01T11:00:00")
    assert check_time_conflict(start1, end1, start2, end2) is False

def test_fully_wrapped():
    start1 = datetime.fromisoformat("2025-09-01T10:00:00")
    end1 = datetime.fromisoformat("2025-09-01T12:00:00")
    start2 = datetime.fromisoformat("2025-09-01T10:30:00")
    end2 = datetime.fromisoformat("2025-09-01T11:00:00")
    assert check_time_conflict(start1, end1, start2, end2) is True
