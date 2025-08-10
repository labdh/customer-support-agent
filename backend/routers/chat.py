from fastapi import APIRouter, HTTPException
from config.settings import MOCK_ORDERS
from models.schemas import ChatRequest, ChatResponse
from services.ai_service import ai_service
from services.action_service import action_service
from services.logger_service import logger_service
from datetime import datetime

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Main chat endpoint for user interactions."""
    print("request",request)
    try:
        user_message = request.message
        session_id = request.session_id
        
        if not user_message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Check for pending action confirmation
        pending = action_service.get_pending_action(session_id)
        if pending:
            if action_service.is_yes(user_message):
                result = await action_service.execute_mock_action(pending["action_type"], pending["order_id"])
                action_service.clear_pending_action(session_id)
                
                # Log the interaction
                logger_service.log_chat(session_id, user_message, f"✅ {result['message']}", result)
                
                return ChatResponse(
                    reply=f"✅ {result['message']}" if result["success"] else f"❌ {result['message']}",
                    session_id=session_id,
                    action_triggered=result
                )
            
            if action_service.is_no(user_message):
                action_service.clear_pending_action(session_id)
                reply = "Okay, I won't proceed with that action. Let me know if you need anything else."
                
                # Log the interaction
                logger_service.log_chat(session_id, user_message, reply, {"success": False, "message": "User declined confirmation."})
                
                return ChatResponse(
                    reply=reply,
                    session_id=session_id,
                    action_triggered={"success": False, "message": "User declined confirmation.", "order_id": pending["order_id"], "action_type": pending["action_type"]}
                )
        
        # Get conversation history for context
        conversation_history = ai_service.get_conversation_history(session_id)

        # Detect action intent with conversation context
        action_intent = action_service.detect_action_intent_with_llm(user_message, conversation_history)
        
        # Get or create conversation chain for this session
        conversation = ai_service.create_conversation_chain(session_id)
        
        # Get response from LangChain
        response = conversation.predict(input=user_message)
        
        # Clean up the response (remove any extra formatting)
        reply = response.strip()
        
        # Execute action if detected
        action_result = None
        if action_intent and action_intent["confidence"] > 0.6:  # Lowered threshold for context-aware detection
            order_id = action_intent["order_id"] or action_service.get_last_order_id_from_memory(session_id, conversation_history)
            
            if order_id:
                # Check if this is a refund or cancel action that needs confirmation
                if action_intent["action_type"] in ["refund", "cancel_order"] and not pending and MOCK_ORDERS[order_id]["status"] not in ["refunded", "canceled"]:
                    action_service.set_pending_action(session_id, action_intent["action_type"], order_id)
                    action_text = "refund" if action_intent["action_type"] == "refund" else "cancel"
                    reply = f"Please confirm: do you want to {action_text} order {order_id}? (yes/no)"
                    
                    # Log the interaction
                    logger_service.log_chat(session_id, user_message, reply, {"pending": True, "action_type": action_intent["action_type"], "order_id": order_id})

                    return ChatResponse(
                        reply=reply, 
                        session_id=session_id, 
                        action_triggered={"pending": True, "action_type": action_intent["action_type"], "order_id": order_id}
                    )
                
                # Execute the action
                action_result = await action_service.execute_mock_action(
                    action_intent["action_type"], 
                    order_id
                )
            else:
                # Ask for order number if not provided
                if action_intent["action_type"] == "refund":
                    reply += "\n\nCould you please provide your order number so I can process your refund?"
                elif action_intent["action_type"] == "cancel_order":
                    reply += "\n\nCould you please provide your order number so I can process your cancellation?"
                elif action_intent["action_type"] == "track_order":
                    reply += "\n\nCould you please provide your order number so I can check the status?"
                elif action_intent["action_type"] == "check_delivery":
                    reply += "\n\nCould you please provide your order number so I can check the delivery status?"
        
        # Log the conversation
        logger_service.log_chat(session_id, user_message, reply, action_result)
        
        return ChatResponse(
            reply=reply, 
            session_id=session_id,
            action_triggered=action_result
        )
    
    except Exception as e:
        # Log the error
        logger_service.log_error(request.session_id, str(e))
        raise HTTPException(status_code=500, detail="An error occurred while processing your request")

@router.delete("/{session_id}")
async def clear_conversation(session_id: str):
    """Clear conversation memory for a specific session."""
    
    ai_service.clear_session(session_id)
    action_service.clear_pending_action(session_id)
    
    return {"message": f"Conversation memory cleared for session: {session_id}"}

@router.get("/sessions")
async def list_sessions():
    """List all active conversation sessions."""
    return {"sessions": ai_service.get_all_sessions()} 