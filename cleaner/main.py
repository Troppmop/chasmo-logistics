from confluent_kafka import Consumer, KafkaException, Producer
from pandas import DataFrame

from config import Settings

class KafkaProducer:
    def __init__(self, config):
        self.producer = Producer(config)

    def produce(self, topic, value):
        self.producer.produce(topic=topic, value=value)

    def flush(self):
        self.producer.flush()

    def close(self):
        self.producer.flush()
        self.producer.close()

class KafkaConsumer:
    def __init__(self, config):
        self.consumer = Consumer(config)

    def subscribe(self, topics):
        self.consumer.subscribe(topics)

    def poll(self, timeout=1.0):
        return self.consumer.poll(timeout)

    def close(self):
        self.consumer.close()
config = Settings()
consumer_config = {
    'bootstrap.servers': config.KAFKA_BOOTSTRAP_SERVERS,
    'group.id': config.KAFKA_GROUP_ID,
    'auto.offset.reset': 'earliest'
}
producer_config = {
    'bootstrap.servers': config.KAFKA_BOOTSTRAP_SERVERS
}

consumer = KafkaConsumer(consumer_config)
producer = KafkaProducer(producer_config)

consumer.subscribe(["personnel_ingest"])
while True:
    msg = consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(f"Consumer error: {msg.error()}")
        continue

    # Process the message (e.g., clean data, transform, etc.)
    data = msg.value().decode('utf-8')
    print(f"Received message: {data}")
    df = DataFrame([data])  # Example transformation to DataFrame
    
    print(f"DataFrame created: {df}")
    # Here you would add your cleaning logic to the DataFrame
    cleaned_data = df  # Placeholder for cleaned data

    # Produce cleaned data to another Kafka topic
    producer.produce(topic='personnel_cleaned', value=cleaned_data.to_json(orient='records'))