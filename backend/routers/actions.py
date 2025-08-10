from fastapi import APIRouter, HTTPException
from models.schemas import ActionRequest, ActionResponse
from services.action_service import action_service
from datetime import datetime

router = APIRouter(prefix="/api", tags=["actions"])

@router.post("/refund", response_model=ActionResponse)
async def process_refund(request: ActionRequest):
    """Process a refund request."""
    
    result = await action_service.execute_mock_action("refund", request.order_id, request.customer_name)
    
    return ActionResponse(
        success=result["success"],
        message=result["message"],
        order_id=request.order_id,
        action_type="refund",
        timestamp=datetime.now().isoformat()
    )

@router.post("/cancel-order", response_model=ActionResponse)
async def cancel_order(request: ActionRequest):
    """Cancel an order."""
    
    result = await action_service.execute_mock_action("cancel_order", request.order_id, request.customer_name)
    
    return ActionResponse(
        success=result["success"],
        message=result["message"],
        order_id=request.order_id,
        action_type="cancel_order",
        timestamp=datetime.now().isoformat()
    )

@router.post("/track-order", response_model=ActionResponse)
async def track_order(request: ActionRequest):
    """Track an order."""
    
    result = await action_service.execute_mock_action("track_order", request.order_id, request.customer_name)
    
    return ActionResponse(
        success=result["success"],
        message=result["message"],
        order_id=request.order_id,
        action_type="track_order",
        timestamp=datetime.now().isoformat()
    )

@router.post("/check-delivery", response_model=ActionResponse)
async def check_delivery(request: ActionRequest):
    """Check delivery status."""
    
    result = await action_service.execute_mock_action("check_delivery", request.order_id, request.customer_name)
    
    return ActionResponse(
        success=result["success"],
        message=result["message"],
        order_id=request.order_id,
        action_type="check_delivery",
        timestamp=datetime.now().isoformat()
    )

@router.get("/orders")
async def list_orders():
    """List all mock orders."""
    return {"orders": action_service.get_mock_orders()}

@router.get("/orders/{order_id}")
async def get_order(order_id: str):
    """Get specific order details."""
    
    order = action_service.get_mock_order(order_id)
    if order:
        return {"order": order}
    else:
        raise HTTPException(status_code=404, detail="Order not found") 