Here's a detailed explanation of the Kafka docker-compose file in markdown format:

# Kafka Docker Compose Configuration

[Home](kafka_example_explanation.md)

This `docker-compose.yml` file sets up a single-node Kafka cluster using KRaft mode, which doesn't require Zookeeper. Here's a breakdown of its components:

## Version

```yaml
version: "3"
```

This specifies the version of the Docker Compose file format.

## Services

```yaml
services:
  kafka:
```

Defines a single service named "kafka".

### Image

```yaml
image: confluentinc/cp-kafka:7.5.0
```

Uses the Confluent Platform Kafka image, version 7.5.0.

### Port Mapping

```yaml
ports:
  - "9092:9092"
```

Maps the container's port 9092 to the host's port 9092, allowing external access to Kafka.

### Environment Variables

```yaml
environment:
```

Sets up the Kafka broker configuration:

- `KAFKA_NODE_ID: 1`: Unique ID for this Kafka node.
- `KAFKA_LISTENER_SECURITY_PROTOCOL_MAP`: Defines security protocols for different listeners.
- `KAFKA_ADVERTISED_LISTENERS`: Specifies the listeners advertised to clients.
- `KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1`: Sets replication factor for offset topics to 1 (suitable for single-node setups).
- `KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS: 0`: Disables the initial rebalance delay for consumer groups.
- `KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1`: Minimum in-sync replicas for transaction state log.
- `KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1`: Replication factor for transaction state log.
- `KAFKA_PROCESS_ROLES: 'broker,controller'`: Configures this node to act as both broker and controller in KRaft mode.
- `KAFKA_CONTROLLER_QUORUM_VOTERS: '1@kafka:29093'`: Specifies the controller quorum voters.
- `KAFKA_LISTENERS`: Defines the listeners for various protocols.
- `KAFKA_INTER_BROKER_LISTENER_NAME: 'PLAINTEXT'`: Sets the listener used for inter-broker communication.
- `KAFKA_CONTROLLER_LISTENER_NAMES: 'CONTROLLER'`: Specifies the listener for controller communications.
- `KAFKA_LOG_DIRS: '/tmp/kraft-combined-logs'`: Defines the directory for Kafka logs.

### Volume Mounting

```yaml
volumes:
  - ./kafka-data:/var/lib/kafka/data
```

Mounts a local directory `./kafka-data` to `/var/lib/kafka/data` in the container, ensuring data persistence across container restarts.

## Usage

To use this configuration:

1. Run `docker-compose up -d` in the same directory to start Kafka.
2. Connect to Kafka at `localhost:9092` in your applications.

This setup provides a simple, single-node Kafka cluster suitable for development and testing purposes. It uses KRaft mode, which is Kafka's newer, Zookeeper-free architecture, making it more representative of modern Kafka deployments.
