import pytest
from httpx import AsyncClient
from app.main import app

import asyncio

@pytest.mark.asyncio
async def test_cancel_valid():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Assume interview_id "12345" is valid and exists in the mock DB
        response = await ac.delete("/cancel/12345")
        assert response.status_code == 200
        data = response.json()
        assert data.get("interview_id") == "12345"
        assert data.get("cancelled") is True

@pytest.mark.asyncio
async def test_cancel_invalid():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Use an invalid/nonexistent interview_id
        response = await ac.delete("/cancel/doesnotexist")
        assert response.status_code == 404
        data = response.json()
        assert "error" in data or "detail" in data
