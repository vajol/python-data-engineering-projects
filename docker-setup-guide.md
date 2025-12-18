# Docker Desktop Setup Guide

[Home](README.md#introduction)

## Windows

1. Download Docker Desktop for Windows from the [official website](https://www.docker.com/products/docker-desktop).
2. Double-click the installer to run it.
3. Follow the installation wizard.
4. Once installed, start Docker Desktop.

## Linux

Docker Desktop is available for Ubuntu and Debian-based distros:

1. Download Docker Desktop for Linux from the [official website](https://docs.docker.com/desktop/install/linux-install/).
2. Install the package using your distro's package manager:

   ```
   sudo apt-get update
   sudo apt-get install ./docker-desktop-<version>-<arch>.deb
   ```

3. Start Docker Desktop from your applications menu.

## macOS

1. Download Docker Desktop for Mac from the [official website](https://www.docker.com/products/docker-desktop).
2. Double-click the DMG file and drag Docker to the Applications folder.
3. Open Docker from the Applications folder.

## Basic Docker Compose Commands for Python Examples

These commands assume you have a `docker-compose.yml` file in your current directory. Make sure your file is correctly set up for your Python project before running these commands.

- Start your services:

  ```
  docker-compose up
  ```

- Start services in detached mode:

  ```
  docker-compose up -d
  ```

- Stop services:

  ```
  docker-compose down
  ```

- View logs of all services:

  ```
  docker-compose logs
  ```

- View logs of a specific service:

  ```
  docker-compose logs service_name
  ```

- Rebuild services:

  ```
  docker-compose build
  ```

- List running services:

  ```
  docker-compose ps
  ```

- Run a command in a service:

  ```
  docker-compose run service_name command
  ```

  For example, to run a Python script:

  ```
  docker-compose run web python script.py
  ```

- Scale a service:
  ```
  docker-compose up -d --scale service_name=3
  ```

Remember to replace `service_name` with your actual service name as defined in your `docker-compose.yml` file.

## Basic Docker Commands for Python Examples

Make sure to replace `my-python-app` and `my-container` with your actual image and container names.

- Build a Docker image:

  ```
  docker build -t my-python-app .
  ```

- Run a Docker container:

  ```
  docker run -it --name my-container my-python-app
  ```

- Stop a running container:

  ```
  docker stop my-container
  ```

- Remove a container:

  ```
  docker rm my-container
  ```

- List running containers:

  ```
  docker ps
  ```

- List all containers (including stopped ones):

  ```
  docker ps -a
  ```

- View container logs:
  ```
  docker logs my-container
  ```
