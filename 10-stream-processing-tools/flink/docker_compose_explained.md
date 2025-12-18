# Flink Docker Compose Explanation

[Home](pyflink_example_explanation.md)

This document explains the Docker Compose configuration for setting up an Apache Flink cluster.

## Overview

The `docker-compose.yml` file defines a Flink cluster with two main services:

1. Job Manager
2. Task Manager

It uses the official Apache Flink Docker image and sets up volumes for job submission and checkpointing.

## Configuration Breakdown

### Version

```yaml
version: "3"
```

This specifies that we're using version 3 of the Docker Compose file format.

### Services

The configuration defines two services: `jobmanager` and `taskmanager`.

#### Job Manager

```yaml
jobmanager:
  image: apache/flink:latest
  ports:
    - "8081:8081"
  command: jobmanager
  environment:
    - |
      FLINK_PROPERTIES=
      jobmanager.rpc.address: jobmanager
      state.backend: filesystem
      state.checkpoints.dir: file:///flink-checkpoints
  volumes:
    - ./jobs:/opt/flink/jobs
    - flink-checkpoints:/flink-checkpoints
```

- Uses the latest Apache Flink image
- Exposes port 8081 for the Flink Web UI
- Runs in jobmanager mode
- Sets Flink properties for RPC address and state backend
- Mounts local `./jobs` directory and a named volume for checkpoints

#### Task Manager

```yaml
taskmanager:
  image: apache/flink:latest
  depends_on:
    - jobmanager
  command: taskmanager
  scale: 1
  environment:
    - |
      FLINK_PROPERTIES=
      jobmanager.rpc.address: jobmanager
      taskmanager.numberOfTaskSlots: 2
      state.backend: filesystem
      state.checkpoints.dir: file:///flink-checkpoints
  volumes:
    - ./jobs:/opt/flink/jobs
    - flink-checkpoints:/flink-checkpoints
```

- Uses the same Flink image
- Depends on the jobmanager service
- Runs in taskmanager mode
- Can be scaled (currently set to 1 instance)
- Sets Flink properties including number of task slots
- Mounts the same volumes as the jobmanager

### Volumes

```yaml
volumes:
  flink-checkpoints:
```

This defines a named volume `flink-checkpoints` for persistent storage of Flink checkpoints.

## Key Features

1. **Scalability**: The Task Manager service can be easily scaled by adjusting the `scale` parameter.
2. **Persistence**: Uses volumes for job submission (`./jobs`) and checkpointing (`flink-checkpoints`).
3. **Configuration**: Flink properties are set via environment variables, allowing easy customization.
4. **Web Interface**: The Job Manager's web UI is exposed on port 8081.
5. **State Backend**: Configured to use the filesystem for state backend, suitable for testing and development.

## Running the Cluster

To start the Flink cluster:

1. Ensure Docker and Docker Compose are installed on your system.
2. Navigate to the directory containing the `docker-compose.yml` file.
3. Run the following command:

   ```
   docker-compose up -d
   ```

4. Access the Flink Web UI at `http://localhost:8081`.

To stop the cluster:

```
docker-compose down
```

This Docker Compose configuration provides a convenient way to set up a Flink environment for development and testing purposes, with easy scaling and persistent storage for jobs and checkpoints.
