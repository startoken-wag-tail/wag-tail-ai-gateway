"""Simple caching utilities"""

import redis
import json
import hashlib
from typing import Optional, Dict, Any

# Redis client
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def get_cache(prompt: str) -> Optional[Dict[Any, Any]]:
    """Get cached response"""
    key = hashlib.md5(prompt.encode()).hexdigest()
    cached = r.get(f"cache:{key}")
    if cached:
        return json.loads(cached)
    return None
    
def set_cache(prompt: str, response: Dict[Any, Any], ttl: int = 3600):
    """Set cache with TTL"""
    key = hashlib.md5(prompt.encode()).hexdigest()
    r.setex(f"cache:{key}", ttl, json.dumps(response))
