from fastapi import FastAPI, Request
from datetime import datetime, timezone
import json
import os

app = FastAPI()

DATA_FILE = "health_data.jsonl"


def load_records():
    if not os.path.exists(DATA_FILE):
        return []

    records = []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return records


@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/health")
async def receive_health(request: Request):
    data = await request.json()

    record = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "payload": data,
    }

    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    return {"status": "received"}


@app.get("/health-count")
def health_count():
    records = load_records()
    return {"count": len(records)}


@app.get("/latest-health")
def latest_health():
 from fastapi import FastAPI, Request
from datetime import datetime, timezone
import json
import os

app = FastAPI()

DATA_FILE = "health_data.jsonl"


def load_records():
    if not os.path.exists(DATA_FILE):
        return []

    records = []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return records


@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/health")
async def receive_health(request: Request):
    data = await request.json()

    record = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "payload": data,
    }

    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    return {"status": "received"}


@app.get("/health-count")
def health_count():
    records = load_records()
    return {"count": len(records)}


@app.get("/latest-health")
def latest_health():
    records = load_records()
    if not records:
        return {"status": "no_data"}
    return records[-1]
