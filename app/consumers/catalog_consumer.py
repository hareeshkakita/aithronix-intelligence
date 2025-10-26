from app.core.kafka_client import consumer
from app.handlers.catalog_handler import CatalogHandler

class CatalogConsumer:
    def __init__(self, consumer_instance: consumer, handler: CatalogHandler):
        self.consumer = consumer_instance
        self.handler = handler

    def start(self):
        self.consumer.subscribe(["product.created"])
        while True:
            msg = self.consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print(f"Kafka error: {msg.error()}")
                continue
            self.handler.handle_product_created(msg.value().decode("utf-8"))
            self.consumer.commit()