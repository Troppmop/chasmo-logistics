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

from fastapi import FastAPI

settings = Settings()  # Load configuration settings from environment variables or .env file

def create_connections():
    # Create connections to all databases and services
    try:

        postgres_conn = PostgresConnection(
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            db=settings.POSTGRES_DB,
            host=settings.POSTGRES_HOST,
            port=settings.POSTGRES_PORT
        )
    except Exception as e:
        print(f"Error creating PostgreSQL connection: {e}")
        postgres_conn = None
    try:        
        kafka_producer = KafkaProducer(config={
            'bootstrap.servers': settings.KAFKA_BOOTSTRAP_SERVERS,
            'group.id': settings.KAFKA_GROUP_ID,
            'auto.offset.reset': settings.KAFKA_AUTO_OFFSET_RESET,
            'enable.auto.commit': settings.KAFKA_ENABLE_AUTO_COMMIT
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
            username=settings.MONGO_INITDB_ROOT_USERNAME,
            password=settings.MONGO_INITDB_ROOT_PASSWORD,
            database=settings.MONGO_INITDB_DATABASE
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

app = FastAPI()

@app.get("/connections")
def check_connections():
    postgres_conn, kafka_producer, redis_client, mongo_conn, elastic_conn = create_connections()
    try:
        # Check PostgreSQL connection
        pg_connection = postgres_conn.connect()
        if pg_connection:
            postgres_conn.close(pg_connection)
        
        # Check Kafka connection
        kafka_producer.produce(settings.KAFKA_TOPIC, key="test", value="test")
        kafka_producer.flush()
        
        # Check Redis connection
        redis_client.set("test_key", "test_value")
        if redis_client.get("test_key") != b'test_value':
            raise Exception("Redis connection failed")
        
        # Check MongoDB connection
        mongo_conn.connect()
        mongo_conn.disconnect()
        
        # Check Elasticsearch connection
        import asyncio
        loop = asyncio.get_event_loop()
        loop.run_until_complete(elastic_conn.connect())
        loop.run_until_complete(elastic_conn.disconnect())
        
        return {"status": "All connections successful"}
    except Exception as e:
        return {"status": "Connection failed", "error": str(e)}