from typing import Dict, Any
from datetime import datetime, timedelta

class CacheEntry:
    def __init__(self, value: Any, expires_at: datetime):
        self.value = value
        self.expires_at = expires_at

class Cache:
    def __init__(self, default_ttl_seconds: int = 300): # Default TTL of 5 minutes
        self._cache: Dict[str, CacheEntry] = {}
        self.default_ttl_seconds = default_ttl_seconds

    def get(self, key: str) -> Any | None:
        entry = self._cache.get(key)
        if entry and entry.expires_at > datetime.now():
            return entry.value
        elif entry:
            self.delete(key) # Expired, remove it
        return None

    def set(self, key: str, value: Any, ttl_seconds: int | None = None):
        if ttl_seconds is None:
            ttl_seconds = self.default_ttl_seconds
        expires_at = datetime.now() + timedelta(seconds=ttl_seconds)
        self._cache[key] = CacheEntry(value, expires_at)

    def delete(self, key: str):
        if key in self._cache:
            del self._cache[key]

    def clear(self):
        self._cache = {}

cache = Cache() # Instantiate a global cache object
