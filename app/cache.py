import redis
from app.config import settings

pool = redis.ConnectionPool.from_url(settings.redis_url, decode_responses=True)
r = redis.Redis(connection_pool=pool)

def get(key: str):
    return r.get(key)

def setex(key: str, ttl: int, value: str):
    r.setex(key, ttl, value)
