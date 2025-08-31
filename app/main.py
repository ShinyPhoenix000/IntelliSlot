


"""
Main entry point for the IntelliSlot FastAPI application.
Sets up CORS, routers, and logging.
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import schedule, cancel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("intellislot")

app: FastAPI = FastAPI(title="IntelliSlot - Smart Interview Scheduling API")

# CORS middleware for all origins (for testing and frontend integration)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(schedule.router, prefix="/schedule")
app.include_router(cancel.router, prefix="/cancel")

@app.get("/")
def root() -> dict:
    """Root endpoint for health check and welcome message."""
    logger.info("Root endpoint accessed.")
    return {"message": "Welcome to IntelliSlot API - Smart Interview Scheduling"}

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting IntelliSlot API with Uvicorn...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
