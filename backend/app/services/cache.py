"""Caching service for responses."""
from functools import lru_cache
from typing import Optional
import hashlib
import time


class ResponseCache:
    """Simple in-memory cache for responses."""
    
    def __init__(self, ttl: int = 3600):
        """
        Initialize cache.
        
        Args:
            ttl: Time to live in seconds (default: 1 hour)
        """
        self.cache = {}
        self.ttl = ttl
    
    def _get_key(self, query: str) -> str:
        """Generate cache key from query."""
        return hashlib.md5(query.lower().strip().encode()).hexdigest()
    
    def get(self, query: str) -> Optional[str]:
        """
        Get cached response.
        
        Args:
            query: User query
            
        Returns:
            Cached response or None
        """
        key = self._get_key(query)
        if key in self.cache:
            entry = self.cache[key]
            if time.time() - entry['timestamp'] < self.ttl:
                return entry['response']
            else:
                # Expired, remove it
                del self.cache[key]
        return None
    
    def set(self, query: str, response: str):
        """
        Cache a response.
        
        Args:
            query: User query
            response: Response to cache
        """
        key = self._get_key(query)
        self.cache[key] = {
            'response': response,
            'timestamp': time.time()
        }
    
    def clear(self):
        """Clear all cached entries."""
        self.cache.clear()
    
    def size(self) -> int:
        """Get cache size."""
        return len(self.cache)


# Global cache instance
response_cache = ResponseCache(ttl=3600)  # 1 hour TTL

