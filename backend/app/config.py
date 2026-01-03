"""Configuration management for the application."""
import os
from typing import List
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""
    
    # Ollama
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
    
    # ChromaDB
    chroma_db_path: str = os.getenv("CHROMA_DB_PATH", "./data/chroma_db")
    
    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./data/app.db")
    
    # OpenAI (optional)
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    
    # Admin
    admin_api_key: str = os.getenv("ADMIN_API_KEY", "your-secret-key-here")
    
    # CORS
    cors_origins: List[str] = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")


settings = Settings()

