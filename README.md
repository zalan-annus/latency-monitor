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
    └──   stores results in [Redis]
```

## Technical decisions
- **Alpine**: used Alpine-based images for the containers to minimize container size, and to make the build faster.
- **0.0.0.0**: Configured uvicorn to listen on all interfaces in the container, so with port forwarding it can route external requests to the API.
- **Limited history**: Capped the number of stored results at 100 per website.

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
#### There are two ways to add a new site to monitor:
#### a) FastAPI Built-in UI:
```text
1. Go to:  http://localhost:8000/docs
2. Select [POST /websites]
3. Click on the [try it out] button
4. Here you can enter the URL
```
#### b) curl command:
```bash
curl -X POST "http://localhost:8000/websites" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'
```

### Check the monitoring results:
```
1. Go to http://localhost:8000/status
2. Here you can see the previous results.
```
