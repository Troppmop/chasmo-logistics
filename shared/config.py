from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    MONGO_INITDB_ROOT_USERNAME: str = Field(..., description="MongoDB root username")
    MONGO_INITDB_ROOT_PASSWORD: str = Field(..., description="MongoDB root password")
    MONGO_INITDB_DATABASE: str = Field(..., description="MongoDB database name")
    POSTGRES_USER: str = Field(..., description="PostgreSQL user")
    POSTGRES_PASSWORD: str = Field(..., description="PostgreSQL password")
    POSTGRES_DB: str = Field(..., description="PostgreSQL database name")
    POSTGRES_HOST: str = Field(..., description="PostgreSQL host address")
    POSTGRES_PORT: int = Field(..., description="PostgreSQL port number")
    REDIS_HOST: str = Field(..., description="Redis host address")
    REDIS_PORT: int = Field(..., description="Redis port number")
    ELASTICSEARCH_HOST: str = Field(..., description="Elasticsearch host address")
    ELASTICSEARCH_PORT: int = Field(..., description="Elasticsearch port number")
    KAFKA_BOOTSTRAP_SERVERS: str = Field(..., description="Kafka bootstrap servers")
    KAFKA_TOPIC: str = Field(..., description="Kafka topic")
    KAFKA_GROUP_ID: str = Field(..., description="Kafka group ID")
    KAFKA_AUTO_OFFSET_RESET: str = Field(..., description="Kafka auto offset reset")
    KAFKA_ENABLE_AUTO_COMMIT: bool = Field(..., description="Kafka enable auto commit")
    class Config:
        env_file = ".env"
    