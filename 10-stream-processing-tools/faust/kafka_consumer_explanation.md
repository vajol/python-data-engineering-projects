# Kafka Consumer Explanation

[Home](faust_example_explained.md)

This document explains the Kafka consumer script provided in `kafka_consumer.py`, which is used to verify the output of the Faust application in `faust_example.py`.

## Overview

The `kafka_consumer.py` script demonstrates how to:

1. Create a Kafka consumer
2. Subscribe to a specific topic
3. Continuously read and display messages from that topic

This script is designed to work with the Faust application in `faust_example.py`, consuming the processed data output by the Faust app.

## Code Explanation

### Imports and Kafka Consumer Setup

```python
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'category-revenue',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)
```

This section:

- Imports the necessary libraries
- Creates a Kafka consumer configured to:
  - Subscribe to the 'category-revenue' topic
  - Connect to a Kafka broker running on `localhost:9092`
  - Start reading from the earliest available message (`auto_offset_reset='earliest'`)
  - Deserialize message values from JSON

### Message Consumption Loop

```python
print("Waiting for messages. To exit press CTRL+C")
for message in consumer:
    print(f"Received message: {message.value}")
```

This loop:

1. Prints a startup message
2. Continuously iterates over messages received by the consumer
3. Prints each received message's value

The loop will continue indefinitely until the script is interrupted (e.g., by pressing CTRL+C).

## Using with Faust Example

This Kafka consumer script is designed to work in conjunction with the Faust application in `faust_example.py`. Here's how they interact:

1. The Faust app (`faust_example.py`) processes incoming orders and calculates category revenues.
2. The Faust app sends the calculated category revenues to the 'category-revenue' topic.
3. This consumer script (`kafka_consumer.py`) reads from the 'category-revenue' topic, displaying the processed results.

To use this consumer with the Faust application:

1. Ensure the Kafka broker is running (using the Docker Compose setup).
2. Start the Faust application:
   ```
   faust -A faust_example worker -l info
   ```
3. In a separate terminal, run the Kafka producer script to generate sample orders:
   ```
   python kafka_producer.py
   ```
4. In another terminal, run this Kafka consumer script:
   ```
   python kafka_consumer.py
   ```

You should see this consumer displaying the category revenue updates processed by the Faust application, demonstrating the end-to-end flow of data through the system.

## Key Features

1. **Real-time Data Consumption**: Continuously reads messages from the Kafka topic as they are produced.
2. **JSON Deserialization**: Demonstrates how to deserialize JSON-encoded messages from Kafka.
3. **Earliest Offset**: Configured to read all messages from the beginning of the topic, ensuring no data is missed.
4. **Simple Output**: Provides a straightforward way to visualize the output of the Faust application.

This consumer script, when used with the Faust example and the Kafka producer, completes the demonstration of a simple event-driven, real-time data processing system. It allows you to observe the final output of the stream processing pipeline, verifying that the Faust application is correctly calculating and updating category revenues based on the incoming orders.
