"""Chat routes for the API."""
from fastapi import APIRouter, HTTPException, Depends, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session
from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag import RAGService
from app.services.llm import LLMService
from app.services.learning import LearningService
from app.services.cache import response_cache
from app.models.database import get_db
import uuid
import logging

logger = logging.getLogger(__name__)

# Rate limiter (will be set from main app)
limiter = Limiter(key_func=get_remote_address)

router = APIRouter(prefix="/api/chat", tags=["chat"])

# Initialize services (singleton pattern)
rag_service = RAGService()
llm_service = LLMService()
learning_service = LearningService()


@router.post("", response_model=ChatResponse)
@limiter.limit("10/minute")
async def chat(request: Request, chat_request: ChatRequest, db: Session = Depends(get_db)):
    """
    Chat endpoint - answer questions using RAG + LLM.
    
    Args:
        request: FastAPI request object (for rate limiting)
        chat_request: Chat request with message and optional session_id
        db: Database session
        
    Returns:
        Chat response with answer and session_id
    """
    if not chat_request.message or not chat_request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    # Generate or use session ID
    session_id = chat_request.session_id or str(uuid.uuid4())
    
    try:
        # Check cache first
        cached_response = response_cache.get(chat_request.message.strip())
        if cached_response:
            logger.info(f"Cache hit for query: {chat_request.message[:50]}...")
            chunks = rag_service.retrieve(chat_request.message.strip(), n_results=10)
            sources = [chunk['id'] for chunk in chunks]
            return ChatResponse(
                response=cached_response,
                session_id=session_id,
                sources=sources
            )
        
        # Generate response using RAG + LLM
        logger.info(f"Generating response for query: {chat_request.message[:50]}...")
        # Retrieve more context chunks for better answers (up to 10, or all if less)
        response_text = await llm_service.generate_with_rag(
            rag_service,
            chat_request.message.strip(),
            n_context=10  # Increased from 5 to 10 for better context
        )
        
        # Cache the response
        response_cache.set(chat_request.message.strip(), response_text)
        
        # Get source chunks for transparency
        chunks = rag_service.retrieve(chat_request.message.strip(), n_results=10)
        sources = [chunk['id'] for chunk in chunks]
        
        # Store Q&A pattern for learning
        try:
            learning_service.store_qa_pattern(chat_request.message.strip(), db)
        except Exception as e:
            # Don't fail the request if learning fails
            logger.warning(f"Failed to store QA pattern: {e}")
        
        return ChatResponse(
            response=response_text,
            session_id=session_id,
            sources=sources
        )
    
    except Exception as e:
        logger.error(f"Error generating response: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error generating response: {str(e)}"
        )

