"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from app.config import settings
from app.routes import chat, voice, admin, profile
from app.models.database import init_db
from app.middleware.logging import LoggingMiddleware
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Initialize database
init_db()

# Initialize FastAPI app
app = FastAPI(
    title="Agentic Resume API",
    description="API for Agentic Video Resume system",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Logging middleware
app.add_middleware(LoggingMiddleware)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Set limiter in chat router
from app.routes import chat as chat_router
chat_router.limiter = limiter

# Include routers
app.include_router(chat.router)
app.include_router(voice.router)
app.include_router(admin.router)
app.include_router(profile.router)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    from app.services.rag import RAGService
    import httpx
    
    # Check Ollama connection
    ollama_connected = False
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{settings.ollama_base_url}/api/tags", timeout=5.0)
            ollama_connected = response.status_code == 200
    except:
        pass
    
    # Check vector DB
    rag_service = RAGService()
    stats = rag_service.get_collection_stats()
    vector_db_ready = stats.get('exists', False) and stats.get('document_count', 0) > 0
    
    status = "healthy" if (ollama_connected and vector_db_ready) else "degraded"
    
    return {
        "status": status,
        "ollama_connected": ollama_connected,
        "vector_db_ready": vector_db_ready
    }


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Agentic Resume API",
        "docs": "/docs",
        "health": "/health"
    }

