import os
import time
import threading
import requests
from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI()

SERVICE_URL = os.getenv("SERVICE_URL")
SERVICE_NAME = os.getenv("SERVICE_NAME")

REQUEST_COUNTER = Counter(
    "service_health_checks_total",
    "Total successful health checks",
    ["service_name"]
)

def poll_service():
    while True:
        try:
            response = requests.get(SERVICE_URL, timeout=2)
            if response.status_code == 200:
                REQUEST_COUNTER.labels(service_name=SERVICE_NAME).inc()
        except Exception:
            pass
        time.sleep(5)

@app.on_event("startup")
def start_polling():
    thread = threading.Thread(target=poll_service)
    thread.daemon = True
    thread.start()

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)