import json
import random
from datetime import datetime
from confluent_kafka import Producer, Consumer, KafkaError
from confluent_kafka.admin import AdminClient, NewTopic

# Kafka configuration
kafka_config = {
    'bootstrap.servers': 'localhost:9092',
    'client.id': 'ecommerce-data-processor'
}

# Create topics
admin_client = AdminClient(kafka_config)
topic_list = [
    NewTopic("raw_orders", num_partitions=3, replication_factor=1),
    NewTopic("processed_orders", num_partitions=3, replication_factor=1),
    NewTopic("order_analytics", num_partitions=1, replication_factor=1)
]
admin_client.create_topics(topic_list)

# Producer function to simulate incoming orders
def produce_order(producer):
    order = {
        'order_id': random.randint(1000, 9999),
        'user_id': random.randint(1, 100),
        'product_id': random.randint(1, 1000),
        'quantity': random.randint(1, 5),
        'price': round(random.uniform(10, 1000), 2),
        'timestamp': datetime.now().isoformat()
    }
    producer.produce('raw_orders', key=str(order['order_id']), value=json.dumps(order))
    print(f"Produced: {order}")
    producer.flush()

# Consumer function to process orders
def process_orders(consumer, producer):
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue
            else:
                print(f"Consumer error: {msg.error()}")
                break

        order = json.loads(msg.value())
        print(f"Consumed: {order}")
        
        # Process the order (e.g., validate, enrich)
        processed_order = order.copy()
        processed_order['total_value'] = order['quantity'] * order['price']
        processed_order['status'] = 'processed'

        # Produce to processed_orders topic
        producer.produce('processed_orders', key=str(order['order_id']), value=json.dumps(processed_order))
        
        # Update analytics
        update_analytics(processed_order, producer)

# Function to update real-time analytics
def update_analytics(order, producer):
    # In a real scenario, you might use a state store. Here we'll just produce to a topic.
    analytics_update = {
        'timestamp': datetime.now().isoformat(),
        'total_orders': 1,
        'total_value': order['total_value']
    }
    producer.produce('order_analytics', value=json.dumps(analytics_update))

# Main execution
if __name__ == "__main__":
    # Set up producer
    producer = Producer(kafka_config)

    # Produce some sample orders
    for _ in range(10):
        produce_order(producer)

    # Set up consumer
    consumer_config = kafka_config.copy()
    consumer_config.update({
        'group.id': 'order-processing-group',
        'auto.offset.reset': 'earliest'
    })
    consumer = Consumer(consumer_config)
    consumer.subscribe(['raw_orders'])

    # Process orders
    try:
        process_orders(consumer, producer)
    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()