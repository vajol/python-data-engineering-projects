# Kafka Producer Explanation

[Home](faust_example_explained.md)

This document explains the Kafka producer script provided in `kafka_producer.py`, which is used to test the Faust application in `faust_example.py`.

## Overview

The `kafka_producer.py` script demonstrates how to:

1. Create a Kafka producer
2. Generate sample order data
3. Send messages to a Kafka topic

This script is designed to work with the Faust application in `faust_example.py`, providing test data for the stream processing example.

## Code Explanation

### Imports and Kafka Producer Setup

```python
from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)
```

This section imports necessary libraries and creates a Kafka producer. The producer is configured to:

- Connect to a Kafka broker running on `localhost:9092`
- Serialize message values as JSON

### Sample Data

```python
products = [
    {"id": "P1", "name": "T-shirt", "category": "Clothing", "price": 19.99},
    {"id": "P2", "name": "Jeans", "category": "Clothing", "price": 49.99},
    {"id": "P3", "name": "Sneakers", "category": "Footwear", "price": 79.99},
    {"id": "P4", "name": "Laptop", "category": "Electronics", "price": 999.99},
    {"id": "P5", "name": "Smartphone", "category": "Electronics", "price": 599.99}
]
```

This list defines sample products with their IDs, names, categories, and prices. These will be used to generate random orders.

### Order Generation

```python
def generate_order():
    product = random.choice(products)
    return {
        "order_id": f"ORD-{random.randint(1000, 9999)}",
        "product_id": product["id"],
        "category": product["category"],
        "price": product["price"],
        "quantity": random.randint(1, 5)
    }
```

This function generates a random order by:

1. Selecting a random product from the `products` list
2. Creating an order with a unique ID, product details, and a random quantity

### Sending Messages

```python
for _ in range(20):  # Send 20 messages
    order = generate_order()
    producer.send('orders', value=order)
    print(f"Sent order: {order}")
    time.sleep(1)  # Wait for 1 second between messages

producer.flush()
```

This loop:

1. Generates 20 random orders
2. Sends each order to the 'orders' topic in Kafka
3. Prints the sent order for visibility
4. Waits for 1 second between messages to simulate real-time order generation

Finally, `producer.flush()` ensures all messages are sent before the script ends.

## Using with Faust Example

This Kafka producer script is designed to work in conjunction with the Faust application in `faust_example.py`. Here's how they interact:

1. The Faust app (`faust_example.py`) sets up a consumer for the 'orders' topic.
2. This producer script (`kafka_producer.py`) sends sample order data to the 'orders' topic.
3. The Faust app processes these orders in real-time, calculating category revenues.

To test the Faust application:

1. Ensure the Kafka broker is running (using the Docker Compose setup).
2. Start the Faust application:
   ```
   faust -A faust_example worker -l info
   ```
3. In a separate terminal, run this Kafka producer script:
   ```
   python kafka_producer.py
   ```

You should see the Faust application processing the orders sent by this producer script, demonstrating the real-time stream processing capabilities of the Faust app.

## Key Features

1. **Real-time Data Simulation**: Generates and sends sample order data to mimic a real e-commerce system.
2. **JSON Serialization**: Demonstrates how to serialize complex data structures for Kafka messages.
3. **Controlled Message Rate**: Uses `time.sleep()` to control the rate of message production, simulating a more realistic scenario.
4. **Integration with Faust Example**: Provides test data that matches the expected format of the Faust application, allowing for end-to-end testing of the stream processing pipeline.

This producer script, when used with the Faust example, provides a complete demonstration of a simple event-driven, real-time data processing system using Kafka and Faust.
