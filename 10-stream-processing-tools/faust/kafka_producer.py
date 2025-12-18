from kafka import KafkaProducer
import json
import time
import random

# Create a Kafka producer
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# List of sample products and categories
products = [
    {"id": "P1", "name": "T-shirt", "category": "Clothing", "price": 19.99},
    {"id": "P2", "name": "Jeans", "category": "Clothing", "price": 49.99},
    {"id": "P3", "name": "Sneakers", "category": "Footwear", "price": 79.99},
    {"id": "P4", "name": "Laptop", "category": "Electronics", "price": 999.99},
    {"id": "P5", "name": "Smartphone", "category": "Electronics", "price": 599.99}
]

# Function to generate a random order
def generate_order():
    product = random.choice(products)
    return {
        "order_id": f"ORD-{random.randint(1000, 9999)}",
        "product_id": product["id"],
        "category": product["category"],
        "price": product["price"],
        "quantity": random.randint(1, 5)
    }

# Send messages
for _ in range(20):  # Send 20 messages
    order = generate_order()
    producer.send('orders', value=order)
    print(f"Sent order: {order}")
    time.sleep(1)  # Wait for 1 second between messages

producer.flush()