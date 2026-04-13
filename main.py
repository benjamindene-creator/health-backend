from fastapi import FastAPI, Request
from datetime import datetime
import json

app = FastAPI()

DATA_FILE = "health_data.jsonl"

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/health")
async def receive_health(request: Request):
    data = await request.json()

    record = {
        "received_at": datetime.utcnow().isoformat() + "Z",
        "payload": data,
    }

    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    return {"status": "received"}

