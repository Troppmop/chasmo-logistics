from contextlib import asynccontextmanager
from urllib import request

from shared.schemas.convoys import Convoy
from shared.schemas.equipment import Equipment
from shared.schemas.personnel import Personnel
from shared.schemas.locations import Location
from shared.schemas.targets import Target
from shared.schemas.weapons import Weapon
from shared.config import Settings
from shared.connections.postgres import PostgresConnection
from shared.connections.kafka import KafkaProducer
from shared.connections.redis import RedisClient
from shared.connections.mongo import MongoDBConnection
from shared.connections.elastic import ElasticConnection
from routes.router import router

from fastapi import FastAPI, Request, HTTPException

settings = Settings()  # Load configuration settings from environment variables or .env file




def create_connections():
    # Create connections to all databases and services
    try:

        postgres_conn = PostgresConnection(
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            database=settings.POSTGRES_DB,
            host=settings.POSTGRES_HOST,
            port=settings.POSTGRES_PORT
        )
    except Exception as e:
        print(f"Error creating PostgreSQL connection: {e}")
        postgres_conn = None
    try:        
        kafka_producer = KafkaProducer(config={
            'bootstrap.servers': settings.KAFKA_BOOTSTRAP_SERVERS
        })
    except Exception as e:
        print(f"Error creating Kafka producer: {e}")
        kafka_producer = None
    try:
        redis_client = RedisClient(host=settings.REDIS_HOST, port=settings.REDIS_PORT)
    except Exception as e:
        print(f"Error creating Redis client: {e}")
        redis_client = None
    try:
        mongo_conn = MongoDBConnection(
            
            uri=f"mongodb://{settings.MONGO_INITDB_ROOT_USERNAME}:{settings.MONGO_INITDB_ROOT_PASSWORD}@mongodb:27017",
            database_name=settings.MONGO_INITDB_DATABASE
        )
    except Exception as e:
        print(f"Error creating MongoDB connection: {e}")
        mongo_conn = None
    try:
        elastic_conn = ElasticConnection(
            host=settings.ELASTICSEARCH_HOST,
            port=settings.ELASTICSEARCH_PORT
        )
    except Exception as e:
        print(f"Error creating Elasticsearch connection: {e}")
        elastic_conn = None

    return postgres_conn, kafka_producer, redis_client, mongo_conn, elastic_conn

@asynccontextmanager
async def lifecycle(app: FastAPI):
    # Create connections on startup
    postgres_conn, kafka_producer, redis_client, mongo_conn, elastic_conn = create_connections()
    app.state.postgres = postgres_conn
    app.state.kafka = kafka_producer
    app.state.redis = redis_client
    app.state.mongo = mongo_conn
    app.state.elastic = elastic_conn
    yield  # This is where the application runs
    app.state.postgres = None
    app.state.kafka = None
    app.state.redis = None
    app.state.mongo = None
    app.state.elastic = None
    # Close connections on shutdown
    if postgres_conn:
        postgres_conn.close_all()
    if kafka_producer:
        kafka_producer.producer.flush()
        kafka_producer.producer.close()
    if redis_client:
        redis_client.close()
    if mongo_conn:
        mongo_conn.disconnect()
    if elastic_conn:
        await elastic_conn.disconnect()

app = FastAPI(lifespan=lifecycle)
app.include_router(router)  # Include your API routes here (e.g., from routes.personnel import router as personnel_router)
@app.get("/connections")
async def check_connections(): # Changed to async def
    postgres_conn, kafka_producer, redis_client, mongo_conn, elastic_conn = create_connections()
    try:
        # Check PostgreSQL connection
        pg_connection = postgres_conn.connect()
        if pg_connection:
            postgres_conn.close(pg_connection)
        
        # Check Kafka connection
        kafka_producer.produce(settings.KAFKA_TOPIC, value="test")
        kafka_producer.producer.flush()
        
        # Check Redis connection
        redis_client.set("test_key", "test_value")
        if redis_client.get("test_key") != b'test_value':
            raise Exception("Redis connection failed")
        
        # Check MongoDB connection
        mongo_conn.connect()
        mongo_conn.disconnect()
        
        # Check Elasticsearch connection (Awaiting the async methods directly)
        await elastic_conn.connect()
        await elastic_conn.disconnect()
        
        return {"status": "All connections successful"}
    except Exception as e:
        return {"status": "Connection failed", "error": str(e)}

