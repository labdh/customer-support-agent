from pydantic import BaseModel
from typing import Optional, Dict, Any

class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    reply: str
    session_id: str
    action_triggered: Optional[Dict[str, Any]] = None

class ActionRequest(BaseModel):
    """Request model for action endpoints."""
    action_type: str
    order_id: str
    customer_name: Optional[str] = None
    reason: Optional[str] = None

class ActionResponse(BaseModel):
    """Response model for action endpoints."""
    success: bool
    message: str
    order_id: str
    action_type: str
    timestamp: str

class HealthResponse(BaseModel):
    """Response model for health check endpoint."""
    status: str
    timestamp: str

class SessionResponse(BaseModel):
    """Response model for session management endpoints."""
    message: str

class SessionsListResponse(BaseModel):
    """Response model for listing sessions."""
    sessions: list

class OrdersResponse(BaseModel):
    """Response model for orders endpoint."""
    orders: Dict[str, Any]

class OrderResponse(BaseModel):
    """Response model for single order endpoint."""
    order: Dict[str, Any] 