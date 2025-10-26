import redis
from app.core.config import settings

cache = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)

def get_cache(key):
    return cache.get(key)

def set_cache(key, value, ttl=3600):
    cache.set(key, value, ttl)