"""Index chunks into ChromaDB vector database."""
import os
from pathlib import Path
from typing import List, Dict
import chromadb
from chromadb.config import Settings


class VectorIndexer:
    """Index text chunks into ChromaDB."""
    
    def __init__(self, db_path: str, collection_name: str = "karan_resume"):
        """
        Initialize vector indexer.
        
        Args:
            db_path: Path to ChromaDB storage
            collection_name: Name of the collection
        """
        self.db_path = db_path
        self.collection_name = collection_name
        
        # Ensure directory exists
        os.makedirs(db_path, exist_ok=True)
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def index_chunks(self, chunks: List[Dict]) -> int:
        """
        Index chunks into ChromaDB.
        
        Args:
            chunks: List of chunks with 'text', 'embedding', and 'metadata'
            
        Returns:
            Number of chunks indexed
        """
        if not chunks:
            return 0
        
        # Prepare data for ChromaDB
        ids = []
        embeddings = []
        documents = []
        metadatas = []
        
        for i, chunk in enumerate(chunks):
            chunk_id = f"chunk_{i}_{chunk.get('metadata', {}).get('chunk_id', i)}"
            ids.append(chunk_id)
            
            # Embedding is required
            if 'embedding' not in chunk:
                raise ValueError(f"Chunk {i} missing embedding")
            
            embeddings.append(chunk['embedding'])
            documents.append(chunk['text'])
            
            # Prepare metadata (ChromaDB requires string values)
            metadata = {}
            for key, value in chunk.get('metadata', {}).items():
                if isinstance(value, (str, int, float, bool)):
                    metadata[key] = str(value)
            
            metadatas.append(metadata)
        
        # Add to collection
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )
        
        return len(chunks)
    
    def clear_collection(self):
        """Clear all documents from the collection."""
        # Delete and recreate collection
        try:
            self.client.delete_collection(name=self.collection_name)
        except:
            pass
        
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def get_collection_stats(self) -> Dict:
        """Get statistics about the collection."""
        count = self.collection.count()
        return {
            'collection_name': self.collection_name,
            'document_count': count,
            'db_path': self.db_path
        }

