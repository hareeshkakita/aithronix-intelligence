from app.core.kafka_client import consumer
from app.handlers.catalog_handler import CatalogHandler
from app.consumers.catalog_consumer import CatalogConsumer

def main():
    handler = CatalogHandler()
    product_consumer = CatalogConsumer(consumer, handler)

    product_consumer.start()

if __name__ == "__main__":
    main()