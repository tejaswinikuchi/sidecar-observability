from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from collections import deque

app = FastAPI()

# Store last 10 logs in memory
logs_storage = deque(maxlen=10)

@app.post("/logs")
async def receive_logs(request: Request):
    log_data = await request.json()

    # Store log
    logs_storage.append(log_data)

    return JSONResponse(status_code=202, content={"message": "Log accepted"})

@app.get("/logs")
def get_logs():
    return list(logs_storage)

@app.get("/health")
def health():
    return {"status": "healthy"}