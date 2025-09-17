import pytest
from httpx import AsyncClient
from app.main import app

import asyncio

@pytest.mark.asyncio
async def test_schedule_valid():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        payload = {
            "candidate_name": "Alice Johnson",
            "email": "alice@example.com",
            "preferred_time": "2025-09-01T10:00:00"
        }
        response = await ac.post("/schedule", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data.get("scheduled") is True

@pytest.mark.asyncio
async def test_schedule_invalid_missing_fields():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        payload = {
            "candidate_name": "Alice Johnson"
            # Missing email and preferred_time
        }
        response = await ac.post("/schedule", json=payload)
        assert response.status_code == 422
