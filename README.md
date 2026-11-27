# Uptime & Latency monitoring app

A containerized monitor application that checks the status and the latency of the given websites, and stores the history in Redis.

## Tech stack
- Python, FastAPI
- Redis
- Docker
- Docker Compose

## Architecture
```
[FastAPI app] ── background thread pings sites every 15s
    └──   stores results in Redis database
```

## Getting started
### To run the application use these commands:
#### 1. Clone the repo and navigate to the project folder:
```bash
git clone https://github.com/zalan-annus/latency-monitor
cd latency-monitor
```
#### 2. Start the containers:
```bash
docker compose up -d --build
```
The application runs locally on port 8000:
```
http://localhost:8000
```

## Endpoints:
- GET /status: check the stored monitoring history
- POST /websites: add a new site to monitor

## Examples

### Add a website to monitor:
#### There's two ways to add a new site to monitor:
#### a) FastAPI Built-in UI:
```text
1. Go to:  http://localhost:8000/docs
2. Select [POST /websites]
3. Click on the [try it out] button
4. Here you can enter the URL
```
#### b) Bash command:
```bash
curl -X POST "http://localhost:8000/websites" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'
```
