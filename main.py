import requests
from fastapi import FastAPI
import threading
import time


app = FastAPI()
websites = []

results = {}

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
                results[site] = {
                    "status": "OK" if res.status_code < 400 else "DEGRADED",
                    "status_code": res.status_code,
                    "latency": latency,
                }
            except requests.RequestException as e:
                results[site] = {
                    "status": "DOWN",
                    "error": str(e)

                }
        print("Monitoring tick finished.")
        time.sleep(15)


@app.on_event("startup")
def start_monitoring():
    t = threading.Thread(target=monitor_loop, daemon=True)
    t.start()


