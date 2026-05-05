from confluent_kafka import Producer

class KafkaProducer:
    def __init__(self, config):
        self.producer = Producer(config)

    def produce(self, topic, value):
        self.producer.produce(topic, value)
        self.producer.flush()

    