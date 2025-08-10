# E-commerce Support Chat API (Stan)

A FastAPI-based backend for an AI-powered customer support chat agent that can trigger actions like refunds, order tracking, and delivery checks.

## Features

- **AI-Powered Chat**: Uses OpenAI's GPT-4o with LangChain for conversation memory
- **Action Detection**: Automatically detects and processes action requests
- **Mock API System**: Simulates real e-commerce operations
- **Session Management**: Maintains conversation context across messages
- **RESTful API**: Clean, documented endpoints for all operations

## Action System

The chatbot can automatically detect and process the following actions:

### 🔍 **Action Detection**

The system automatically detects action intent from user messages:

- **Refunds**: "refund", "return money", "get my money back", "cancel order"
- **Order Tracking**: "track", "where is my order", "order status", "delivery"
- **Delivery Checks**: "coupon not received", "where is my coupon", "delivery issue"

### 📋 **Supported Actions**

1. **Refund Processing**
   - Processes refunds for valid orders
   - Prevents duplicate refunds
   - Returns refund amount and processing time

2. **Order Tracking**
   - Provides order status and details
   - Shows customer information and amount
   - Handles invalid order numbers

3. **Delivery Status**
   - Checks coupon delivery status
   - Provides delivery confirmation
   - Suggests spam folder check

## API Endpoints

### Chat Endpoint

**POST /chat**
```json
{
  "message": "I need a refund for order ORD-001",
  "session_id": "optional-session-id"
}
```

Response:
```json
{
  "reply": "I understand you need a refund for order ORD-001. Let me process that for you right away.",
  "session_id": "session-id",
  "action_triggered": {
    "success": true,
    "message": "Refund processed successfully for order ORD-001. Amount: $25.99 will be credited to your account within 3-5 business days.",
    "order_id": "ORD-001",
    "action_type": "refund",
    "amount": 25.99
  }
}
```

### Direct Action APIs

**POST /api/refund**
```json
{
  "action_type": "refund",
  "order_id": "ORD-001",
  "customer_name": "John Doe"
}
```

**POST /api/track-order**
```json
{
  "action_type": "track_order",
  "order_id": "ORD-002",
  "customer_name": "Jane Smith"
}
```

**POST /api/check-delivery**
```json
{
  "action_type": "check_delivery",
  "order_id": "ORD-003",
  "customer_name": "Bob Johnson"
}
```

### Mock Data APIs

**GET /api/orders** - List all mock orders
**GET /api/orders/{order_id}** - Get specific order details

## Mock Data

The system includes mock order data for testing:

```json
{
  "ORD-001": {
    "customer": "John Doe",
    "amount": 25.99,
    "status": "active",
    "coupon_type": "restaurant"
  },
  "ORD-002": {
    "customer": "Jane Smith", 
    "amount": 15.50,
    "status": "active",
    "coupon_type": "retail"
  }
}
```

## Setup Instructions

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Environment Variables
Create a `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Start the Server
```bash
python app.py
```

The server will run on `http://127.0.0.1:5000`

## Testing

Run the test script to verify action functionality:

```bash
python test_actions.py
```

This will test:
- Chat endpoint with action triggers
- Direct API calls
- Mock data endpoints

## Example Conversations

### Refund Request
**User**: "I need a refund for order ORD-001"
**Stan**: "I understand you need a refund for order ORD-001. Let me process that for you right away."

✅ **Action Result**: "Refund processed successfully for order ORD-001. Amount: $25.99 will be credited to your account within 3-5 business days."

### Order Tracking
**User**: "Track my order ORD-002"
**Stan**: "I'll check the status of your order ORD-002 for you."

✅ **Action Result**: "Order ORD-002 status: active. Customer: Jane Smith, Amount: $15.50"

### Delivery Check
**User**: "Where is my coupon for order ORD-003?"
**Stan**: "Let me check the delivery status of your coupon for order ORD-003."

✅ **Action Result**: "Coupon for order ORD-003 was delivered to your email on 2024-01-15. Please check your spam folder if you haven't received it."

## Action Detection Logic

The system uses keyword matching and regex patterns to detect:

1. **Action Keywords**: Identifies intent from user message
2. **Order Number Extraction**: Uses regex to find order IDs (ORD-001, ORD-002, etc.)
3. **Confidence Scoring**: Assigns confidence levels to detected actions
4. **Fallback Handling**: Asks for missing information when needed

## Error Handling

- **Invalid Order Numbers**: Returns appropriate error messages
- **Already Refunded Orders**: Prevents duplicate refunds
- **Missing Information**: Prompts user for required details
- **API Failures**: Graceful error handling with user-friendly messages

## Development

### Adding New Actions

1. Add action keywords to `detect_action_intent()`
2. Implement action logic in `execute_mock_action()`
3. Create new API endpoint if needed
4. Update system prompt for new action types

### Extending Mock Data

- Add new orders to `mock_orders` dictionary
- Include required fields: customer, amount, status, coupon_type
- Test with action endpoints

## API Documentation

- **Swagger UI**: http://127.0.0.1:5000/docs
- **ReDoc**: http://127.0.0.1:5000/redoc

## Conversation Memory Features

### Session Management
- Each conversation is tracked by a unique `session_id`
- If no `session_id` is provided, a default session is used
- Conversations maintain context across multiple messages

### Memory Persistence
- Conversation history is stored in memory (can be extended to database)
- Stan remembers previous messages and can refer back to them
- Context is maintained throughout the entire conversation

### Session Operations
- **Clear Conversation**: `DELETE /chat/{session_id}` - Clears memory for a specific session
- **List Sessions**: `GET /chat/sessions` - Lists all active conversation sessions

## Local Development

The server runs on `127.0.0.1:5000` for local development. The frontend should be configured to connect to this address.

## Conversation Memory Benefits

- **Context Awareness**: Stan remembers previous messages and can refer back to them
- **Consistent Responses**: Maintains personality and knowledge across the conversation
- **Better User Experience**: Users don't need to repeat information
- **Session Isolation**: Multiple users can have separate conversations
- **Memory Management**: Conversations can be cleared when needed

## Troubleshooting

### Dependency Conflicts
If you encounter dependency conflicts during installation:

1. **Update pip**: `pip install --upgrade pip`
2. **Install one by one**: Use the provided `install_dependencies.py` script
3. **Virtual environment**: Use a clean virtual environment

### Action Detection Issues
- Check that order numbers follow the pattern "ORD-XXX"
- Verify action keywords are spelled correctly
- Test with the provided test script

### API Connection Issues
- Ensure the server is running on the correct port
- Check CORS configuration for frontend integration
- Verify environment variables are set correctly 