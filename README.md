# docker-complex

[![Build Status](https://travis-ci.com/locnguyen1986/docker-complex.svg?branch=master)](https://travis-ci.com/locnguyen1986/docker-complex)

## Overview

**docker-complex** is a multi-container Fibonacci calculator application. Users enter an index, and the app computes the Fibonacci value for that index. Results are stored persistently in PostgreSQL and cached in Redis. The architecture demonstrates a production-like multi-service Docker setup using Docker Compose for local development and AWS Elastic Beanstalk for production deployment.

## Architecture

The application is composed of six services:

| Service | Description |
|---|---|
| `client` | React (Create React App) frontend; served via nginx in production |
| `server-api` | Express/Node.js REST API on port 5000; queries Postgres for stored values and publishes new indices to Redis |
| `worker` | Node.js Redis subscriber that computes Fibonacci values and stores results back in Redis |
| `nginx` | Reverse proxy: routes `/api/*` to server-api and `/*` to client; dev port 9090 |
| `postgres` | PostgreSQL database storing previously seen indices |
| `redis` | Redis cache used for pub/sub between server-api and worker, and for caching computed values |

### Request Flow

```
User -> nginx -> client (frontend)
             -> server-api -> worker -> redis
                           -> postgres
```

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) (includes Docker Compose v2), **or** Docker Engine + Docker Compose v1 installed separately
- Node.js (optional — only needed for local development outside Docker)

## Installation

```bash
git clone <repo-url>
cd docker-complex
```

## Running the Project (Development)

```bash
docker-compose up --build
```

Access the app at **http://localhost:9090**.

On subsequent runs (when code has not changed), you can omit `--build`:

```bash
docker-compose up
```

## Running Tests

```bash
docker build -t locnguyen1986/docker-complex -f ./client/Dockerfile.dev ./client
docker run -e CI=true locnguyen1986/docker-complex npm test -- --coverage
```

## Environment Variables

These variables are set automatically by `docker-compose.yml` for local development. For production, they must be configured manually.

| Variable | Default (dev) | Description |
|---|---|---|
| `REDIS_HOST` | `redis` | Redis service hostname |
| `REDIS_PORT` | `6379` | Redis port |
| `PGHOST` | `postgres` | Postgres hostname |
| `PGPORT` | `5432` | Postgres port |
| `PGUSER` | `postgres_user` | Postgres username |
| `PGPASSWORD` | `postgres_password` | Postgres password |
| `PGDATABASE` | `postgres` | Postgres database name |

## CI/CD (Travis CI)

On every push:
- Builds `locnguyen1986/docker-complex` from `client/Dockerfile.dev` and runs tests

On test success, builds production images and pushes to Docker Hub:
- `locnguyen1986/docker-complex-client`
- `locnguyen1986/docker-complex-nginx`
- `locnguyen1986/docker-complex-server`
- `locnguyen1986/docker-complex-worker`

**Required Travis CI environment variables:**
- `DOCKER_ID` — Docker Hub username
- `DOCKER_PASSWORD` — Docker Hub password
- `AWS_ACCESS_KEY` — AWS access key for Elastic Beanstalk deployment
- `AWS_SECRET_KEY` — AWS secret key for Elastic Beanstalk deployment

## Deployment (AWS Elastic Beanstalk)

The app is deployed automatically by Travis CI on pushes to the `master` branch.

- **Region:** ap-southeast-1
- **Application:** `docker-complex`
- **Environment:** `DockerComplex-env`
- **Configuration:** `Dockerrun.aws.json` defines the multi-container configuration for Elastic Beanstalk
