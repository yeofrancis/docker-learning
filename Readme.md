# Project 1 - Flask / Redis App with Docker Compose

## Objective
Run a Flask web application together with Redis using Docker Compose.

Overview

This project demonstrates how to run a multi-container application using Docker Compose.

The application consists of:

A Python Flask web application

A Redis database service

A Dockerfile to package the Flask application

Docker Compose to orchestrate the services

Docker Compose builds the Flask image locally and pulls the Redis image from Docker Hub, then runs both containers in the same network so they can communicate.

### Architecture

Browser
   │
   │  http://localhost:5000
   ▼
Flask Web Container
   │
   │  internal Docker network
   ▼
Redis Container

Flask serves HTTP requests on port 5000

Redis runs as an internal service

Docker Compose provides automatic service discovery

The Flask container connects to Redis using the hostname:
``` redis
```

What I Built
Application

Python Flask web application

Containerization

Dockerfile to package the Flask application

Docker image built locally

Services

Flask web container

Redis container (redis:alpine)

Orchestration

Docker Compose multi-container setup

Service dependency configuration (depends_on)

Networking

Host port 5000 → container port 5000

Internal container-to-container communication

### Project Structure

docker-py-flask-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md

### Docker Compose Configuration

Key points:

build: . → builds Flask image from the Dockerfile

image: redis:alpine → pulls Redis from Docker Hub

depends_on ensures Redis starts before Flask

restart: unless-stopped improves reliability

### Commands Used
```
docker build -t docker-flask-app .

docker compose up --build

docker compose ps

docker compose logs web

docker compose logs redis

curl http://localhost:5000

docker compose down
```
### Verification

After starting the services:
 ``` 
 docker compose ps
 ```

![alt text](image-2.png)


Testing the application:
```
curl http://localhost:5000
```

browser page showing 

![alt text](image.png)

terminal showing curl http://localhost:5000

```
Hello from My Flask App! Visits: 11
```

This confirms:

Flask is reachable on port 5000

Redis is reachable from the Flask container

Redis stores the visit counter

Each request increments the counter

Docker Compose networking works

Multi-container orchestration

### Result

Project 1 completed successfully as a working multi-container Docker Compose application.

The Flask app communicates with Redis and stores a visit counter, proving service-to-service communication inside the Compose network.

## This project covers several fundamental Docker concepts:
Building custom images:

Uses the Dockerfile to build the Flask application image.

Using public images:

Downloads Redis from Docker Hub.

### Multi-container orchestration

Docker Compose manages:

container startup

service dependencies

networking

lifecycle management

### Container networking

Docker Compose automatically creates a network and DNS entry:
``` 
web → redis
```

This allows Flask to connect to Redis using the service name.

### Improvements for Production

This example uses the Flask development server, which is not recommended for production.

Typical production improvements include:

Using Gunicorn or uWSGI instead of the Flask dev server

Adding health checks

Using persistent storage for Redis

Implementing container monitoring and logging

### Learning Outcomes

Through this project I practiced:

Creating a Dockerfile

Building a custom Docker image

Running multiple containers together

Using Docker Compose

Understanding container networking

Mapping host ports to containers

These concepts form the foundation for container orchestration systems like Kubernetes and AKS.