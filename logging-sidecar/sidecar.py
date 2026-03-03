import os
import time
import json
import requests

LOG_FILE = "/var/log/app/app.log"

SERVICE_NAME = os.getenv("SERVICE_NAME", "unknown-service")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
LOG_AGGREGATOR_URL = os.getenv("LOG_AGGREGATOR_URL")

def enrich_log(log_data):
    log_data["service_name"] = SERVICE_NAME
    log_data["environment"] = ENVIRONMENT
    return log_data

def send_log(log_data):
    try:
        requests.post(LOG_AGGREGATOR_URL, json=log_data, timeout=2)
    except Exception as e:
        print("Error sending log:", e)

def tail_file():
    with open(LOG_FILE, "r") as file:
        file.seek(0, 2)  # Move to end of file

        while True:
            line = file.readline()
            if not line:
                time.sleep(1)
                continue

            try:
                log_data = json.loads(line.strip())
                enriched = enrich_log(log_data)
                send_log(enriched)
            except Exception as e:
                print("Error processing log:", e)

if __name__ == "__main__":
    # Wait until log file exists
    while not os.path.exists(LOG_FILE):
        time.sleep(1)

    tail_file()