# Faust Kafka Docker Compose Explanation

This document explains the Docker Compose configuration for setting up a Kafka environment for Faust example.

[Home](faust_example_explained.md)

## Overview

The `docker-compose.yml` file defines a Kafka setup with three main services:

1. Kafka broker
2. Kafka topics generator
3. Kafka UI

It uses Confluent's Kafka images and sets up volumes for data persistence.

## Configuration Breakdown

### Version

```yaml
version: "3"
```

This specifies that we're using version 3 of the Docker Compose file format.

### Services

#### Kafka Broker

```yaml
kafka:
  image: confluentinc/cp-kafka:7.5.0
  ports:
    - "9092:9092"
  environment:
    # ... (environment variables)
  volumes:
    - ./kafka-data:/var/lib/kafka/data
```

- Uses Confluent's Kafka image version 7.5.0
- Exposes port 9092 for client connections
- Sets up various environment variables for Kafka configuration
- Mounts a local directory for data persistence

Key environment variables:

- `KAFKA_ADVERTISED_LISTENERS`: Configures how clients can connect to Kafka
- `KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR`: Set to 1 for a single-node setup
- `KAFKA_PROCESS_ROLES`: Configures this instance as both broker and controller (KRaft mode)

#### Kafka Topics Generator

```yaml
kafka-topics-generator:
  image: confluentinc/cp-kafka:7.5.0
  depends_on:
    - kafka
  command: >
    bash -c
      "sleep 10 &&
       kafka-topics --create --topic orders --partitions 8 --replication-factor 1 --if-not-exists --bootstrap-server kafka:29092 &&
       kafka-topics --create --topic category-revenue --partitions 8 --replication-factor 1 --if-not-exists --bootstrap-server kafka:29092"
```

- Uses the same Kafka image
- Depends on the `kafka` service
- Runs a bash command to create two topics: `orders` and `category-revenue`
- Each topic is created with 8 partitions and a replication factor of 1

#### Kafka UI

```yaml
kafka-ui:
  image: provectuslabs/kafka-ui:latest
  depends_on:
    - kafka
  ports:
    - "8080:8080"
  environment:
    KAFKA_CLUSTERS_0_NAME: local
    KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS: kafka:29092
```

- Uses the Provectus Kafka UI image
- Depends on the `kafka` service
- Exposes port 8080 for web access
- Configures the UI to connect to our local Kafka cluster

## Key Features

1. **Single Node Kafka**: Sets up a single Kafka broker, suitable for development and testing.
2. **KRaft Mode**: Uses Kafka's new KRaft consensus protocol, removing the need for ZooKeeper.
3. **Topic Auto-creation**: Automatically creates required topics on startup.
4. **Data Persistence**: Uses a volume to persist Kafka data across container restarts.
5. **Web UI**: Includes a web-based UI for easy monitoring and management of the Kafka cluster.
6. **Network Configuration**: Properly configured to allow both internal and external connections.

## Running the Kafka Environment

To start the Kafka environment:

1. Ensure Docker and Docker Compose are installed on your system.
2. Navigate to the directory containing the `docker-compose.yml` file.
3. Run the following command:

   ```
   docker-compose up -d
   ```

4. Access the Kafka UI at `http://localhost:8080`.

To stop the environment:

```
docker-compose down
```

This Docker Compose configuration provides a convenient way to set up a Kafka environment for development and testing purposes, with auto-created topics and a web UI for easy management.
