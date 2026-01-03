"""Learning service for tracking and improving Q&A patterns."""
import hashlib
from typing import Optional, Dict, List
from sqlalchemy.orm import Session
from app.models.database import QAPattern, Session as SessionModel, get_db
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class LearningService:
    """Service for learning from Q&A patterns."""
    
    def __init__(self):
        """Initialize learning service."""
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    
    def hash_question(self, question: str) -> str:
        """
        Hash question for anonymization.
        
        Args:
            question: User question
            
        Returns:
            SHA256 hash of question
        """
        return hashlib.sha256(question.lower().strip().encode()).hexdigest()
    
    def store_qa_pattern(self, question: str, db: Session) -> QAPattern:
        """
        Store or update Q&A pattern.
        
        Args:
            question: User question
            db: Database session
            
        Returns:
            QAPattern object
        """
        question_hash = self.hash_question(question)
        
        # Check if pattern exists
        pattern = db.query(QAPattern).filter(QAPattern.question_hash == question_hash).first()
        
        if pattern:
            # Update frequency
            pattern.frequency += 1
            db.commit()
            db.refresh(pattern)
        else:
            # Create new pattern
            pattern = QAPattern(
                question_hash=question_hash,
                frequency=1,
                cluster_id=0  # Will be assigned during clustering
            )
            db.add(pattern)
            db.commit()
            db.refresh(pattern)
        
        return pattern
    
    def cluster_questions(self, db: Session, n_clusters: int = 10) -> Dict[int, List[str]]:
        """
        Cluster similar questions using TF-IDF and cosine similarity.
        
        Args:
            db: Database session
            n_clusters: Number of clusters to create
            
        Returns:
            Dictionary mapping cluster_id to list of question hashes
        """
        # Get all patterns
        patterns = db.query(QAPattern).all()
        
        if len(patterns) < n_clusters:
            # Not enough data to cluster
            return {}
        
        # Extract questions (we only have hashes, so we'll use frequency-based clustering)
        # For now, use simple frequency-based clustering
        # In a real implementation, you'd need to store the actual questions (anonymized)
        # or use a different approach
        
        # Simple approach: cluster by frequency ranges
        clusters = {}
        for pattern in patterns:
            # Simple clustering: group by frequency ranges
            cluster_id = min(pattern.frequency // 2, n_clusters - 1)
            if cluster_id not in clusters:
                clusters[cluster_id] = []
            clusters[cluster_id].append(pattern.question_hash)
            
            # Update pattern with cluster_id
            pattern.cluster_id = cluster_id
        
        db.commit()
        
        return clusters
    
    def get_top_questions(self, db: Session, limit: int = 10) -> List[Dict]:
        """
        Get top questions by frequency.
        
        Args:
            db: Database session
            limit: Number of questions to return
            
        Returns:
            List of question patterns with frequency
        """
        patterns = db.query(QAPattern).order_by(QAPattern.frequency.desc()).limit(limit).all()
        
        return [
            {
                'question_hash': p.question_hash,
                'frequency': p.frequency,
                'cluster_id': p.cluster_id
            }
            for p in patterns
        ]
    
    def get_stats(self, db: Session) -> Dict:
        """
        Get learning system statistics.
        
        Args:
            db: Database session
            
        Returns:
            Statistics dictionary
        """
        total_patterns = db.query(QAPattern).count()
        total_frequency = db.query(QAPattern.frequency).all()
        total_questions = sum(f[0] for f in total_frequency) if total_frequency else 0
        
        return {
            'total_patterns': total_patterns,
            'total_questions_asked': total_questions,
            'unique_questions': total_patterns,
            'average_frequency': total_questions / total_patterns if total_patterns > 0 else 0
        }

