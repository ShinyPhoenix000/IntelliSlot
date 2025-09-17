



import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import schedule

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("intellislot")

app: FastAPI = FastAPI(title="IntelliSlot - Smart Interview Scheduling API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(schedule.router, prefix="/schedule")

@app.get("/")
def root() -> dict:
    logger.info("Root endpoint accessed.")
    return {"message": "Welcome to IntelliSlot API - Smart Interview Scheduling"}

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting IntelliSlot API with Uvicorn...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
