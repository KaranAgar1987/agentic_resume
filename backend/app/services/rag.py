"""RAG (Retrieval-Augmented Generation) service for retrieving relevant context."""
from typing import List, Dict, Optional
import chromadb
from chromadb.config import Settings

from app.utils.embeddings import EmbeddingGenerator
from app.config import settings


class RAGService:
    """Retrieval-Augmented Generation service."""
    
    def __init__(self, collection_name: str = "karan_resume"):
        """
        Initialize RAG service.
        
        Args:
            collection_name: Name of ChromaDB collection
        """
        self.collection_name = collection_name
        self.embedding_gen = EmbeddingGenerator()
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=settings.chroma_db_path,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get collection
        try:
            self.collection = self.client.get_collection(name=collection_name)
        except Exception:
            # Collection doesn't exist yet
            self.collection = None
    
    def retrieve(self, query: str, n_results: int = 5, filter_metadata: Optional[Dict] = None) -> List[Dict]:
        """
        Retrieve relevant chunks for a query.
        
        Args:
            query: User query/question
            n_results: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of relevant chunks with text, metadata, and distance
        """
        if not self.collection:
            return []
        
        # Generate query embedding
        query_embedding = self.embedding_gen.generate_embedding(query)
        
        # Build where clause for metadata filtering
        where = None
        if filter_metadata:
            where = {}
            for key, value in filter_metadata.items():
                where[key] = str(value)
        
        # Query ChromaDB
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where
            )
        except Exception as e:
            print(f"Error querying ChromaDB: {e}")
            return []
        
        # Format results
        chunks = []
        if results['ids'] and len(results['ids']) > 0:
            for i in range(len(results['ids'][0])):
                chunk = {
                    'id': results['ids'][0][i],
                    'text': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                    'distance': results['distances'][0][i] if results['distances'] else None
                }
                chunks.append(chunk)
        
        return chunks
    
    def retrieve_with_context(self, query: str, n_results: int = 5) -> str:
        """
        Retrieve relevant chunks and format as context string.
        
        Args:
            query: User query/question
            n_results: Number of results to return
            
        Returns:
            Formatted context string for LLM
        """
        chunks = self.retrieve(query, n_results)
        
        if not chunks:
            return "No relevant information found in the knowledge base."
        
        # Format chunks as context
        context_parts = []
        for i, chunk in enumerate(chunks, 1):
            section = chunk.get('metadata', {}).get('section', 'unknown')
            text = chunk['text']
            context_parts.append(f"[{i}] Section: {section}\n{text}")
        
        return "\n\n".join(context_parts)
    
    def get_collection_stats(self) -> Dict:
        """Get statistics about the collection."""
        if not self.collection:
            return {
                'collection_name': self.collection_name,
                'document_count': 0,
                'exists': False
            }
        
        return {
            'collection_name': self.collection_name,
            'document_count': self.collection.count(),
            'exists': True
        }

