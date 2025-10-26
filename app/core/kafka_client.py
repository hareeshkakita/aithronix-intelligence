from confluent_kafka import Producer,Consumer
from app.core.config import settings

producer_conf = {'bootstrap.servers': settings.KAFKA_BROKER}
consumer_conf = {'bootstrap.servers': settings.KAFKA_BROKER,
                 'group.id': settings.KAFKA_GROUP,
                 'auto.offset.reset': 'earliest'}

producer = Producer(producer_conf)
consumer = Consumer(consumer_conf)

def publish_message(topic, key, value):
    producer.produce(topic=topic, key=key, value=value)
    producer.flush()