from redis import Redis

class RedisClient:
    def __init__(self, host: str, port: int):
        self.client = Redis(host=host, port=port)

    def set(self, key: str, value: str):
        self.client.set(key, value)

    def get(self, key: str) -> str:
        return self.client.get(key)
    