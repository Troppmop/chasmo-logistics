from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    MONGO_INITDB_ROOT_USERNAME: str 
    MONGO_INITDB_ROOT_PASSWORD: str 
    MONGO_INITDB_DATABASE: str 
    POSTGRES_USER: str 
    POSTGRES_PASSWORD: str 
    POSTGRES_DB: str 
    POSTGRES_HOST: str 
    POSTGRES_PORT: int 
    REDIS_HOST: str 
    REDIS_PORT: int 
    ELASTICSEARCH_HOST: str
    ELASTICSEARCH_PORT: int 
    KAFKA_BOOTSTRAP_SERVERS: str 
    KAFKA_TOPIC: str 
    KAFKA_GROUP_ID: str 
    KAFKA_AUTO_OFFSET_RESET: str
    KAFKA_ENABLE_AUTO_COMMIT: bool 
    class Config:
        env_file = ".env"
    