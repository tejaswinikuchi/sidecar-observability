from fastapi import FastAPI, Response
from datetime import datetime
import json
import os
from threading import Lock

app = FastAPI()

LOG_DIR = "/var/log/app"
LOG_FILE = f"{LOG_DIR}/app.log"

os.makedirs(LOG_DIR, exist_ok=True)

request_count = 0
lock = Lock()

def write_log(level: str, message: str):
    log_entry = {
        "level": level,
        "message": message,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

@app.get("/")
def root():
    global request_count
    with lock:
        request_count += 1
    write_log("info", "Product root endpoint called")
    return {"message": "Product service running"}

@app.get("/health")
def health():
    write_log("info", "Product health check called")
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    global request_count

    metrics_data = f"""
# HELP http_requests_total The total number of HTTP requests.
# TYPE http_requests_total counter
http_requests_total{{method="GET"}} {request_count}
"""

    return Response(content=metrics_data.strip(), media_type="text/plain")