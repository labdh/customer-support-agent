from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import API_TITLE, API_VERSION, ALLOWED_ORIGINS
from routers import chat, actions, health

# Create FastAPI app
app = FastAPI(title=API_TITLE, version=API_VERSION)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(chat.router)
app.include_router(actions.router)

if __name__ == "__main__":
    import uvicorn
    from config.settings import API_HOST, API_PORT
    uvicorn.run("app:app", host=API_HOST, port=API_PORT, reload=True)
