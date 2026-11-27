import requests
from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
import threading
import time
from datetime import datetime 
from zoneinfo import ZoneInfo
import redis
import json

r = redis.Redis(host="redis-db", port=6379, decode_responses=True)

app = FastAPI()

websites = ["https://google.com"]

def monitor_loop():
    print("Monitoring started..")
    while True:
        if not websites: 
            print("No websites added")
            time.sleep(15)
            continue

        for site in websites:
            try:
                res = requests.get(site, timeout=5)
                
                latency = round(res.elapsed.total_seconds() * 1000, 2)
                result = {
                    "timestamp": datetime.now(ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%d %H:%M:%S"),
                    "status": "OK" if res.status_code < 400 else "DEGRADED",
                    "status_code": res.status_code,
                    "latency": latency,
                }
            except requests.RequestException as e:
                result = {
                    "timestamp": datetime.now(ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%d %H:%M:%S"),
                    "status": "DOWN",
                    "error": str(e)
                }

            print(result)
            try:
                r.lpush(site, json.dumps(result))
                r.ltrim(site, 0, 99)
            except redis.RedisError as e:
                print(e)
        

        print("Monitoring tick finished.")
        time.sleep(15)


@app.on_event("startup")
def start_monitoring():
    t = threading.Thread(target=monitor_loop, daemon=True)
    t.start()


@app.get("/status")
def get_status():
    all_results = {}

    for site in websites:
        items_from_db = r.lrange(site, 0, -1)

        site_history = []

        for item in items_from_db:
            site_history.append(json.loads(item))

        all_results[site] = site_history

    return {"results": all_results}

class Website(BaseModel):
    url: HttpUrl


@app.post("/websites")
def add_website(website: Website):
    url = str(website.url)
    if url in websites:
        return {"message": "Website already monitored."}
    websites.append(url)
    return {"message": "Website successfully added."}