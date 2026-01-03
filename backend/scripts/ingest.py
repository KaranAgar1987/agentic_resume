#!/usr/bin/env python3
"""CLI script to ingest resume and build knowledge base."""
import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from ingestion.resume_parser import ResumeParser
from app.utils.chunking import TextChunker
from app.utils.embeddings import EmbeddingGenerator
from ingestion.indexer import VectorIndexer
from app.config import settings


def main():
    parser = argparse.ArgumentParser(description="Ingest resume and build knowledge base")
    parser.add_argument(
        "--resume",
        type=str,
        required=True,
        help="Path to resume file (DOCX or PDF)"
    )
    parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear existing collection before indexing"
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=500,
        help="Target chunk size in tokens (default: 500)"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Resume Ingestion Pipeline")
    print("=" * 60)
    
    # Step 1: Parse resume
    print("\n[1/4] Parsing resume...")
    parser_obj = ResumeParser()
    try:
        parsed_data = parser_obj.parse(args.resume)
        print(f"✓ Parsed resume: {args.resume}")
        print(f"  - Sections found: {[k for k in parsed_data.keys() if k not in ['full_text', 'raw_paragraphs']]}")
    except Exception as e:
        print(f"✗ Error parsing resume: {e}")
        return 1
    
    # Step 2: Chunk text
    print("\n[2/4] Chunking text...")
    chunker = TextChunker(chunk_size=args.chunk_size)
    chunks = chunker.chunk_structured_data(parsed_data)
    print(f"✓ Created {len(chunks)} chunks")
    print(f"  - Average tokens per chunk: {sum(c['tokens'] for c in chunks) / len(chunks) if chunks else 0:.1f}")
    
    if not chunks:
        print("✗ No chunks created. Check resume content.")
        return 1
    
    # Step 3: Generate embeddings
    print("\n[3/4] Generating embeddings...")
    embedding_gen = EmbeddingGenerator()
    print(f"  - Using model: {embedding_gen.model_name}")
    print(f"  - Embedding dimension: {embedding_gen.dimension}")
    
    try:
        chunks_with_embeddings = embedding_gen.generate_embeddings_for_chunks(chunks)
        print(f"✓ Generated embeddings for {len(chunks_with_embeddings)} chunks")
    except Exception as e:
        print(f"✗ Error generating embeddings: {e}")
        return 1
    
    # Step 4: Index into ChromaDB
    print("\n[4/4] Indexing into ChromaDB...")
    indexer = VectorIndexer(
        db_path=settings.chroma_db_path,
        collection_name="karan_resume"
    )
    
    if args.clear:
        print("  - Clearing existing collection...")
        indexer.clear_collection()
    
    try:
        count = indexer.index_chunks(chunks_with_embeddings)
        print(f"✓ Indexed {count} chunks into ChromaDB")
        
        # Get stats
        stats = indexer.get_collection_stats()
        print(f"\nCollection Statistics:")
        print(f"  - Collection: {stats['collection_name']}")
        print(f"  - Documents: {stats['document_count']}")
        print(f"  - DB Path: {stats['db_path']}")
        
    except Exception as e:
        print(f"✗ Error indexing: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    print("\n" + "=" * 60)
    print("✓ Ingestion complete!")
    print("=" * 60)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

