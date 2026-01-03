"""Admin routes for profile management."""
from fastapi import APIRouter, HTTPException, UploadFile, File, Depends, Header
from sqlalchemy.orm import Session
from pathlib import Path
import tempfile
import os

from app.config import settings
from app.models.database import get_db
from app.services.learning import LearningService
from app.services.rag import RAGService
from ingestion.resume_parser import ResumeParser
from app.utils.chunking import TextChunker
from app.utils.embeddings import EmbeddingGenerator
from ingestion.indexer import VectorIndexer

router = APIRouter(prefix="/api/admin", tags=["admin"])

learning_service = LearningService()


def verify_admin_key(x_api_key: str = Header(None)):
    """Verify admin API key."""
    if not x_api_key or x_api_key != settings.admin_api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key


@router.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...),
    clear: bool = False,
    api_key: str = Depends(verify_admin_key)
):
    """
    Upload and index a new resume.
    
    Args:
        file: Resume file (DOCX or PDF)
        clear: Whether to clear existing collection
        api_key: Admin API key (from header)
        
    Returns:
        Indexing results
    """
    # Validate file type
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ['.docx', '.pdf']:
        raise HTTPException(status_code=400, detail="File must be DOCX or PDF")
    
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
        content = await file.read()
        tmp_file.write(content)
        tmp_path = tmp_file.name
    
    try:
        # Parse resume
        parser = ResumeParser()
        parsed_data = parser.parse(tmp_path)
        
        # Chunk text
        chunker = TextChunker()
        chunks = chunker.chunk_structured_data(parsed_data)
        
        if not chunks:
            raise HTTPException(status_code=400, detail="No content extracted from resume")
        
        # Generate embeddings
        embedding_gen = EmbeddingGenerator()
        chunks_with_embeddings = embedding_gen.generate_embeddings_for_chunks(chunks)
        
        # Index into ChromaDB
        indexer = VectorIndexer(
            db_path=settings.chroma_db_path,
            collection_name="karan_resume"
        )
        
        if clear:
            indexer.clear_collection()
        
        count = indexer.index_chunks(chunks_with_embeddings)
        stats = indexer.get_collection_stats()
        
        return {
            "success": True,
            "chunks_indexed": count,
            "collection_stats": stats,
            "sections_found": [k for k in parsed_data.keys() if k not in ['full_text', 'raw_paragraphs']]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing resume: {str(e)}")
    
    finally:
        # Clean up temp file
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


@router.post("/reindex")
async def reindex(
    api_key: str = Depends(verify_admin_key)
):
    """
    Re-index existing resume from data directory.
    
    Args:
        api_key: Admin API key
        
    Returns:
        Re-indexing results
    """
    resume_path = Path(settings.chroma_db_path).parent.parent / "data" / "resume" / "Karan_Agarwal_Test_Architect_SVP.docx"
    
    if not resume_path.exists():
        raise HTTPException(status_code=404, detail="Resume file not found in data directory")
    
    try:
        # Parse and index
        parser = ResumeParser()
        parsed_data = parser.parse(str(resume_path))
        
        chunker = TextChunker()
        chunks = chunker.chunk_structured_data(parsed_data)
        
        embedding_gen = EmbeddingGenerator()
        chunks_with_embeddings = embedding_gen.generate_embeddings_for_chunks(chunks)
        
        indexer = VectorIndexer(
            db_path=settings.chroma_db_path,
            collection_name="karan_resume"
        )
        indexer.clear_collection()
        count = indexer.index_chunks(chunks_with_embeddings)
        
        return {
            "success": True,
            "chunks_indexed": count,
            "collection_stats": indexer.get_collection_stats()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error re-indexing: {str(e)}")


@router.get("/stats")
async def get_stats(
    api_key: str = Depends(verify_admin_key),
    db: Session = Depends(get_db)
):
    """
    Get knowledge base and learning statistics.
    
    Args:
        api_key: Admin API key
        db: Database session
        
    Returns:
        Statistics
    """
    rag_service = RAGService()
    kb_stats = rag_service.get_collection_stats()
    learning_stats = learning_service.get_stats(db)
    
    return {
        "knowledge_base": kb_stats,
        "learning": learning_stats
    }

