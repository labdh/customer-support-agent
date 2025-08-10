# E-commerce Support Chat - Modular Architecture

A modern, modular e-commerce support chatbot with FastAPI backend and React frontend, featuring action detection, conversation memory, and a beautiful UI.

## 🛠️ **Installation & Setup**

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend Setup
```bash
cd frontend
yarn install
yarn start
```

### OpenAI API key setup
create (.env) file in root and add this key OPENAI_API_KEY = <value>

### process to chat

Ask of cancellation for order id any ["ord-001","ord-002","ord-003","ord-004","ord-005"]

## 🏗️ **Modular Architecture**

### Backend Structure
```
backend/
├── config/
│   ├── __init__.py
│   └── settings.py          # Centralized configuration
├── models/
│   ├── __init__.py
│   └── schemas.py           # Pydantic models
├── services/
│   ├── __init__.py
│   ├── ai_service.py        # LangChain & OpenAI integration
│   ├── action_service.py    # Action detection & execution
│   └── logger_service.py    # Chat logging
├── routers/
│   ├── __init__.py
│   ├── chat.py              # Chat endpoints
│   ├── actions.py           # Action API endpoints
│   └── health.py            # Health check endpoints
├── app.py                   # Main FastAPI application
├── requirements.txt
└── README.md
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/
│   │   ├── __init__.ts
│   │   ├── ChatMessage.tsx      # Reusable message component
│   │   ├── ChatInput.tsx        # Reusable input component
│   │   ├── LoadingAnimation.tsx # Loading animation
│   │   ├── ActionResult.tsx     # Action result display
│   │   ├── PredefinedQuestions.tsx # Question buttons
│   │   └── ThemeToggle.tsx      # Theme toggle button
│   ├── contexts/
│   │   ├── __init__.ts
│   │   └── ThemeContext.tsx     # Global theme management
│   ├── hooks/
│   │   ├── __init__.ts
│   │   └── useChat.ts           # Custom chat hook
│   ├── services/
│   │   ├── __init__.ts
│   │   ├── api.ts               # API service layer
│   │   └── session.ts           # Session management
│   ├── types/
│   │   ├── __init__.ts
│   │   ├── chat.ts              # Chat-related types
│   │   └── theme.ts             # Theme-related types
│   ├── constants/
│   │   ├── __init__.ts
│   │   └── questions.ts         # Predefined questions
│   ├── App.tsx                  # Main application component
│   ├── index.tsx                # Application entry point
│   └── themes.css               # Global styles
├── package.json
└── tsconfig.json
```

## 🚀 **Key Features**

### Backend Features
- **Modular Services**: Separated concerns with dedicated services
- **Action Detection**: Smart detection of refund, cancel, track, and delivery requests
- **Conversation Memory**: LangChain-powered conversation context
- **Confirmation Flow**: Yes/no confirmation for destructive actions
- **Mock API System**: Simulated e-commerce operations
- **Comprehensive Logging**: Chat and error logging

### Frontend Features
- **Reusable Components**: Modular, reusable UI components
- **Custom Hooks**: Encapsulated business logic
- **Type Safety**: Full TypeScript support
- **Theme System**: Global light/dark theme toggle
- **Loading States**: Beautiful loading animations
- **Action Results**: Structured display of API responses

## 📡 **API Endpoints**

### Chat Endpoints
- `POST /chat` - Send chat message
- `DELETE /chat/{session_id}` - Clear conversation
- `GET /chat/sessions` - List active sessions

### Action Endpoints
- `POST /api/refund` - Process refund
- `POST /api/cancel-order` - Cancel order
- `POST /api/track-order` - Track order
- `POST /api/check-delivery` - Check delivery
- `GET /api/orders` - List all orders
- `GET /api/orders/{order_id}` - Get specific order

### Health Endpoints
- `GET /health` - Health check
- `GET /` - Root endpoint

## 🎯 **Usage Examples**

### Action Detection
```
User: "I need a refund for order ORD-001"
Bot: "Please confirm: do you want to refund order ORD-001? (yes/no)"

User: "yes"
Bot: "✅ Refund processed successfully for order ORD-001. Amount: $25.99 will be credited to your account within 3-5 business days."
```

### Context Awareness
```
User: "Track my order"
Bot: "Could you please provide your order number so I can check the status?"

User: "ORD-002"
Bot: "✅ Order ORD-002 status: active. Customer: Jane Smith, Amount: $15.5"
```

## 🔧 **Customization**

### Adding New Actions
1. Update `action_service.py` with new action detection logic
2. Add new endpoint in `routers/actions.py`
3. Update mock data in `config/settings.py`

### Adding New Components
1. Create component in `frontend/src/components/`
2. Add types in `frontend/src/types/`
3. Import and use in `App.tsx`

### Modifying Themes
1. Update CSS variables in `frontend/src/themes.css`
2. Modify theme logic in `frontend/src/contexts/ThemeContext.tsx`


## 📝 **Development Guidelines**

### Backend
- Use services for business logic
- Keep routers thin
- Use Pydantic models for validation
- Log all important operations

### Frontend
- Use TypeScript for type safety
- Create reusable components
- Use custom hooks for logic
- Follow React best practices

## 🤝 **Contributing**

1. Follow the modular structure
2. Add proper TypeScript types
3. Include error handling
4. Write tests for new features
5. Update documentation

