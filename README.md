# FastAPI Docker Course API

FastAPI course records API for the Docker assignment.

## Run with Docker Compose

```bash
docker compose up -d --build
docker ps
```

Open:

```text
http://EC2_PUBLIC_IP/courses
```

or:

```text
http://EC2_PUBLIC_IP/docs
```

## Run with Docker

```bash
docker build -t aws-fastapi .
docker run -d --name aws-fastapi -p 80:8000 --restart always aws-fastapi
docker ps
```
