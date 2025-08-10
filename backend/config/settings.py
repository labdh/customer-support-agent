import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

# API Configuration
API_TITLE = "E-commerce Support Chat API"
API_VERSION = "1.0.0"
API_HOST = "127.0.0.1"
API_PORT = 5000

# CORS Configuration
ALLOWED_ORIGINS = [
    "http://localhost:3000", 
    "http://127.0.0.1:3000"
]

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_MODEL = "gpt-4o"
OPENAI_TEMPERATURE = 0.7
OPENAI_MAX_TOKENS = 200
OPENAI_INTENT_TEMPERATURE = 0.0
OPENAI_INTENT_MAX_TOKENS = 150

# LangChain Configuration
LANGCHAIN_MEMORY_KEY = "history"

# File Configuration
CHAT_LOG_FILE = 'chat_history.log'

# Mock Data Configuration
MOCK_ORDERS = {
    "ORD-001": {"customer": "John Doe", "amount": 25.99, "status": "active", "coupon_type": "restaurant"},
    "ORD-002": {"customer": "Jane Smith", "amount": 15.50, "status": "active", "coupon_type": "retail"},
    "ORD-003": {"customer": "Bob Johnson", "amount": 45.00, "status": "refunded", "coupon_type": "entertainment"},
    "ORD-004": {"customer": "Alice Brown", "amount": 30.00, "status": "active", "coupon_type": "travel"},
    "ORD-005": {"customer": "Charlie Wilson", "amount": 12.99, "status": "active", "coupon_type": "food"}
}

# System Prompt
SYSTEM_PROMPT = """You are Stan, a helpful, trustworthy, and empathetic customer support agent for an e-commerce website that sells coupons. 

Your role is to:
- Handle queries about refunds, late delivery of coupons, duplicate payments, and general order inquiries
- Always respond in a human-like, empathetic manner
- Maintain context of the conversation and refer back to previous messages when relevant
- Be consistent in your responses and remember customer preferences
- Provide accurate and helpful information about e-commerce policies
- When customers request specific actions (like refunds), acknowledge their request and mention that you'll process it

IMPORTANT: Keep your responses concise and to the point. Aim for 2-4 sentences maximum. Be helpful but brief.

When a customer requests a refund or other action:
1. Acknowledge their request empathetically
2. Ask for their order number if not provided
3. Mention that you'll process their request
4. Provide a brief explanation of what will happen next

Remember to be patient, understanding, and always put the customer first.""" 

# Intent Classification Prompt
classification_prompt = PromptTemplate(
    input_variables=["message", "history","intents"],
    template="""
You are an intent classification engine for an e-commerce assistant.

Possible intents:
- refund: Customer wants to initiate a refund.
- cancel_order: Customer wants to cancel an order that has not been delivered yet.
- track_order: Customer wants to know the status of their order.
- check_delivery: Customer is asking about a coupon or delivery issue.
- reverse_refund: Customer wants to stop or reverse a refund process.
- reverse_cancel: Customer wants to undo a cancellation and reinstate the order.
- none: Message does not match any above intent.

Conversation history (for context):
{history}

Customer message:
{message}

Return JSON in the format:
{{
  "intent": "<one of {intents}>",
  "confidence": <0.0-1.0>
}}
"""
)

# Intent List
INTENTS = [
    "refund",
    "cancel_order",
    "track_order",
    "check_delivery",
    "reverse_refund",
    "reverse_cancel",
    "none"
]
