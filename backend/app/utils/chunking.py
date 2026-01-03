"""Text chunking utilities for splitting documents into semantic chunks."""
import re
from typing import List, Dict
import tiktoken


class TextChunker:
    """Chunk text into semantic pieces while preserving context."""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Initialize chunker.
        
        Args:
            chunk_size: Target chunk size in tokens
            chunk_overlap: Overlap between chunks in tokens
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        # Use cl100k_base encoding (GPT-4 tokenizer)
        self.encoding = tiktoken.get_encoding("cl100k_base")
    
    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))
    
    def split_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        # Split on sentence endings, preserving the punctuation
        sentences = re.split(r'([.!?]\s+)', text)
        
        # Recombine sentences with their punctuation
        result = []
        for i in range(0, len(sentences) - 1, 2):
            if i + 1 < len(sentences):
                result.append(sentences[i] + sentences[i + 1])
            else:
                result.append(sentences[i])
        
        # Filter out empty sentences
        return [s.strip() for s in result if s.strip()]
    
    def chunk_text(self, text: str, metadata: Dict = None) -> List[Dict]:
        """
        Chunk text into semantic pieces.
        
        Args:
            text: Text to chunk
            metadata: Metadata to attach to each chunk
            
        Returns:
            List of chunk dictionaries with text and metadata
        """
        if not text or not text.strip():
            return []
        
        sentences = self.split_sentences(text)
        chunks = []
        current_chunk = []
        current_tokens = 0
        
        metadata = metadata or {}
        
        for sentence in sentences:
            sentence_tokens = self.count_tokens(sentence)
            
            # If single sentence exceeds chunk size, split it further
            if sentence_tokens > self.chunk_size:
                # Add current chunk if exists
                if current_chunk:
                    chunk_text = ' '.join(current_chunk)
                    chunks.append({
                        'text': chunk_text,
                        'tokens': current_tokens,
                        'metadata': {**metadata, 'chunk_id': len(chunks)}
                    })
                    current_chunk = []
                    current_tokens = 0
                
                # Split large sentence by words
                words = sentence.split()
                word_chunk = []
                word_tokens = 0
                
                for word in words:
                    word_token_count = self.count_tokens(word + ' ')
                    if word_tokens + word_token_count > self.chunk_size and word_chunk:
                        chunks.append({
                            'text': ' '.join(word_chunk),
                            'tokens': word_tokens,
                            'metadata': {**metadata, 'chunk_id': len(chunks), 'split_type': 'word'}
                        })
                        word_chunk = []
                        word_tokens = 0
                    
                    word_chunk.append(word)
                    word_tokens += word_token_count
                
                if word_chunk:
                    current_chunk = word_chunk
                    current_tokens = word_tokens
                continue
            
            # Check if adding this sentence would exceed chunk size
            if current_tokens + sentence_tokens > self.chunk_size and current_chunk:
                # Save current chunk
                chunk_text = ' '.join(current_chunk)
                chunks.append({
                    'text': chunk_text,
                    'tokens': current_tokens,
                    'metadata': {**metadata, 'chunk_id': len(chunks)}
                })
                
                # Start new chunk with overlap
                if self.chunk_overlap > 0 and chunks:
                    # Get last few sentences for overlap
                    overlap_sentences = current_chunk[-3:] if len(current_chunk) >= 3 else current_chunk
                    current_chunk = overlap_sentences
                    current_tokens = sum(self.count_tokens(s) for s in overlap_sentences)
                else:
                    current_chunk = []
                    current_tokens = 0
            
            current_chunk.append(sentence)
            current_tokens += sentence_tokens
        
        # Add final chunk
        if current_chunk:
            chunk_text = ' '.join(current_chunk)
            chunks.append({
                'text': chunk_text,
                'tokens': current_tokens,
                'metadata': {**metadata, 'chunk_id': len(chunks)}
            })
        
        return chunks
    
    def chunk_structured_data(self, structured_data: Dict) -> List[Dict]:
        """
        Chunk structured resume data.
        
        Args:
            structured_data: Parsed resume data with sections
            
        Returns:
            List of chunks with section metadata
        """
        all_chunks = []
        
        # Process each section
        for section_name, section_data in structured_data.items():
            if section_name in ['full_text', 'raw_paragraphs']:
                continue
            
            if isinstance(section_data, list):
                for item in section_data:
                    if item:
                        chunks = self.chunk_text(
                            item,
                            metadata={'section': section_name, 'source': 'resume'}
                        )
                        all_chunks.extend(chunks)
            elif isinstance(section_data, str) and section_data:
                chunks = self.chunk_text(
                    section_data,
                    metadata={'section': section_name, 'source': 'resume'}
                )
                all_chunks.extend(chunks)
        
        # If no structured sections, chunk full text
        if not all_chunks and structured_data.get('full_text'):
            chunks = self.chunk_text(
                structured_data['full_text'],
                metadata={'section': 'full', 'source': 'resume'}
            )
            all_chunks.extend(chunks)
        
        return all_chunks

