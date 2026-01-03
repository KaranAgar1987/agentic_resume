"""Pydantic schemas for request/response models."""
from typing import List, Optional
from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Chat request schema."""
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Chat response schema."""
    response: str
    session_id: str
    sources: List[str] = []


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    ollama_connected: bool
    vector_db_ready: bool

