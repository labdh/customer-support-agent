from fastapi import APIRouter
from models.schemas import HealthResponse
from datetime import datetime

router = APIRouter(tags=["health"])

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy", 
        timestamp=datetime.now().isoformat()
    )

@router.get("/")
async def root():
    """Root endpoint."""
    return {"message": "E-commerce Support Chat API is running"} 