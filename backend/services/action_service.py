import re
from sys import exception
from typing import Optional, Dict, Any, List
from datetime import datetime
from services.ai_service import ai_service
from config.settings import MOCK_ORDERS

class ActionService:
    """Service for handling action detection and execution."""
    
    def __init__(self):
        self.mock_orders = MOCK_ORDERS.copy()
        self.pending_actions: Dict[str, Dict[str, str]] = {}
        self.ORDER_REGEX = re.compile(r'(ord[er]*[-\s]*\d+|\b\d{6,12}\b)', re.I)
    
    def normalize_order_id(self, raw: str) -> Optional[str]:
        """Normalize order ID to ORD-XXX format."""
        if not raw:
            return None
        raw = raw.strip().lower()
        m = re.search(r'ord[er]*[-\s]*(\d+)', raw)
        if m:
            return f"ORD-{int(m.group(1)):03d}"
        m = re.search(r'\b(\d{6,12})\b', raw)
        if m:
            return f"ORD-{int(m.group(1)) % 1000:03d}"
        return None
    
    def extract_order_id_from_text(self, text: str) -> Optional[str]:
        """Extract order ID from text."""
        m = self.ORDER_REGEX.search(text or '')
        return self.normalize_order_id(m.group(0)) if m else None
    
    def get_last_order_id_from_memory(self, session_id: str, conversation_history: List[str]) -> Optional[str]:
        """Get the last order ID mentioned in conversation history."""
        for msg in reversed(conversation_history):
            oid = self.extract_order_id_from_text(msg)
            if oid:
                return oid
        return None
    
    def is_yes(self, text: str) -> bool:
        """Check if text indicates yes."""
        return text.strip().lower() in {"yes", "y", "yeah", "yup", "confirm", "sure", "ok"}
    
    def is_no(self, text: str) -> bool:
        """Check if text indicates no."""
        return text.strip().lower() in {"no", "n", "nope", "cancel", "stop"}
    
    def extract_order_number(self,text: str) -> Optional[str]:
        # Try ORD-XXX format first
        ord_match = re.search(r'ord[er]*[-\s]*(\d+)', text)
        if ord_match:
            return f"ORD-{int(ord_match.group(1)):03d}"
        
        # Try standalone numeric order numbers (6-9 digits)
        num_match = re.search(r'\b(\d{6,9})\b', text)
        if num_match:
            # Convert to ORD format for consistency
            order_num = int(num_match.group(1))
            return f"ORD-{order_num % 1000:03d}"  # Use last 3 digits
            
        return None

    def detect_action_intent_with_llm(self, message: str, conversation_history: list = None) -> Optional[dict]:
        # Step 1: LLM classification
        try: 
            llm_result = ai_service.classify_intent_with_llm(message, conversation_history or [])

            if llm_result["confidence"] >= 0.75  and llm_result["intent"] != "none" :
                return {
                    "action_type": llm_result["intent"],
                    "order_id": self.extract_order_number(message),
                    "confidence": llm_result["confidence"]
                }
            elif llm_result["intent"] == "none" :
                return None

            # Step 2: Fallback to keyword/regex matching
            return self.detect_action_intent(message, conversation_history)
        except exception as e:
            print(f"getting error while running {e}")

    
    def detect_action_intent(self, message: str, conversation_history: List[str] = None) -> Optional[Dict[str, Any]]:
        """Detect if the message contains action intent."""
        message_lower = message.lower()        
        
        # Check if this is a follow-up message with just an order number
        order_id = self.extract_order_number(message_lower)


        if order_id and len(message_lower.split()) <= 3:  # Short message with order number
            # Check if previous messages contained action keywords
            if conversation_history:
                previous_context = " ".join(conversation_history).lower()
                if any(keyword in previous_context for keyword in ['refund', 'return money', 'get my money back', 'cancel order']):
                    return {
                        "action_type": "refund",
                        "order_id": order_id,
                        "confidence": 0.8
                    }
                elif any(keyword in previous_context for keyword in ['track', 'where is my order', 'order status', 'delivery']):
                    return {
                        "action_type": "track_order",
                        "order_id": order_id,
                        "confidence": 0.7
                    }
                elif any(keyword in previous_context for keyword in ['coupon not received', 'where is my coupon', 'delivery issue']):
                    return {
                        "action_type": "check_delivery",
                        "order_id": order_id,
                        "confidence": 0.7
                    }
        
        # Refund detection
        refund_keywords = ['refund', 'return money', 'get my money back', 'cancel order']
        if any(keyword in message_lower for keyword in refund_keywords):
            order_id = self.extract_order_number(message_lower)
            return {
                "action_type": "refund",
                "order_id": order_id,
                "confidence": 0.9
            }
        
        # Cancel order detection
        cancel_keywords = ['cancel order', 'cancel it', 'cancel my order', 'please cancel', 'cancel']
        if any(keyword in message_lower for keyword in cancel_keywords):
            order_id = self.extract_order_number(message_lower)
            return {
                "action_type": "cancel_order",
                "order_id": order_id,
                "confidence": 0.9
            }
        
        # Order tracking detection
        tracking_keywords = ['track', 'where is my order', 'order status', 'delivery']
        if any(keyword in message_lower for keyword in tracking_keywords):
            order_id = self.extract_order_number(message_lower)
            return {
                "action_type": "track_order",
                "order_id": order_id,
                "confidence": 0.8
            }
        
        # Coupon delivery detection
        delivery_keywords = ['coupon not received', 'where is my coupon', 'delivery issue']
        if any(keyword in message_lower for keyword in delivery_keywords):
            order_id = self.extract_order_number(message_lower)
            return {
                "action_type": "check_delivery",
                "order_id": order_id,
                "confidence": 0.8
            }
        
        return None
    
    async def execute_mock_action(self, action_type: str, order_id: str, customer_name: str = None) -> Dict[str, Any]:
        """Execute mock actions by simulating API endpoint behavior."""
        
        if action_type == "refund":
            if order_id in self.mock_orders:
                if self.mock_orders[order_id]["status"] == "refunded":
                    return {
                        "success": False,
                        "message": f"Order {order_id} has already been refunded.",
                        "order_id": order_id,
                        "action_type": "refund"
                    }
                else:
                    self.mock_orders[order_id]["status"] = "refunded"
                    return {
                        "success": True,
                        "message": f"Refund processed successfully for order {order_id}.\n Amount: ${self.mock_orders[order_id]['amount']} will be credited to your account within 3-5 business days.",
                        "order_id": order_id,
                        "action_type": "refund",
                        "amount": self.mock_orders[order_id]["amount"]
                    }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "refund"
                }
        
        elif action_type == "cancel_order":
            if order_id in self.mock_orders:
                if self.mock_orders[order_id]["status"] == "canceled":
                    return {
                        "success": False,
                        "message": f"Order {order_id} is already canceled.",
                        "order_id": order_id,
                        "action_type": "cancel_order"
                    }
                else:
                    self.mock_orders[order_id]["status"] = "canceled"
                    return {
                        "success": True,
                        "message": f"Order {order_id} has been canceled successfully.",
                        "order_id": order_id,
                        "action_type": "cancel_order"
                    }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "cancel_order"
                }
            
        
        elif action_type == "track_order":
            if order_id in self.mock_orders:
                status = self.mock_orders[order_id]["status"]
                return {
                    "success": True,
                    "message": f"Order {order_id} \n status: {status} \n Customer: {self.mock_orders[order_id]['customer']} \n Amount: ${self.mock_orders[order_id]['amount']}",
                    "order_id": order_id,
                    "action_type": "track_order",
                    "order_details": self.mock_orders[order_id]
                }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "track_order"
                }
        
        elif action_type == "check_delivery":
            if order_id in self.mock_orders:
                return {
                    "success": True,
                    "message": f"Coupon for order {order_id} was delivered to your email on {datetime.now().strftime('%Y-%m-%d')}. Please check your spam folder if you haven't received it.",
                    "order_id": order_id,
                    "action_type": "check_delivery"
                }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "check_delivery"
                }
        
        elif action_type == "reverse_refund":
            if order_id in self.mock_orders:
                if self.mock_orders[order_id]["status"] == "refunded":
                    return {
                        "success": True,
                        "message": f"We cannot revert refund process once order is cancelled and amount refunded",
                        "order_id": order_id,
                        "action_type": "reverse_refund"
                    }
                else:
                    return {
                        "success": False,
                        "message": f"Order {order_id} is already active. Cannot refund on active order.",
                        "order_id": order_id,
                        "action_type": "reverse_refund"
                    }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "reverse_refund"
                }
        
        elif action_type == "reverse_cancel":
            if order_id in self.mock_orders:
                if self.mock_orders[order_id]["status"] == "canceled" or self.mock_orders[order_id]["status"] == "refunded":
                    self.mock_orders[order_id]["status"] = "active"
                    return {
                        "success": True,
                        "message": f"Cancel reversal processed successfully for order {order_id}. Your order is now active again.",
                        "order_id": order_id,
                        "action_type": "reverse_cancel"
                    }
                else:
                    return {
                        "success": False,
                        "message": f"Order {order_id} is not in canceled status. Cannot reverse cancellation.",
                        "order_id": order_id,
                        "action_type": "reverse_cancel"
                    }
            else:
                return {
                    "success": False,
                    "message": f"Order {order_id} not found in our system.",
                    "order_id": order_id,
                    "action_type": "reverse_cancel"
                }
        
        elif action_type == "none":
            return {
                "success": True,
                "message": "No specific action required. How else can I help you today?",
                "order_id": order_id,
                "action_type": "none"
            }
        
        return {
            "success": False,
            "message": f"Unknown action type: {action_type}",
            "order_id": order_id,
            "action_type": action_type
        }
    
    def set_pending_action(self, session_id: str, action_type: str, order_id: str) -> None:
        """Set a pending action for confirmation."""
        self.pending_actions[session_id] = {
            "action_type": action_type,
            "order_id": order_id
        }
    
    def get_pending_action(self, session_id: str) -> Optional[Dict[str, str]]:
        """Get pending action for a session."""
        return self.pending_actions.get(session_id)
    
    def clear_pending_action(self, session_id: str) -> None:
        """Clear pending action for a session."""
        if session_id in self.pending_actions:
            del self.pending_actions[session_id]
    
    def get_mock_orders(self) -> Dict[str, Any]:
        """Get all mock orders."""
        return self.mock_orders
    
    def get_mock_order(self, order_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific mock order."""
        return self.mock_orders.get(order_id)

# Global action service instance
action_service = ActionService() 