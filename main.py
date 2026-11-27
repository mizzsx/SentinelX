from typing import Literal, Optional
from collections import deque
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, IPvAnyAddress, Field

from detector import DetectionEngine


app = FastAPI(
    title="SentinelX",
    description="Security Monitoring and Threat Detection Platform",
    version="1.0.0"
)

engine = DetectionEngine()

alerts = deque(maxlen=1000)
total_events = 0

BASE_DIR = Path(__file__).resolve().parent


class SecurityEvent(BaseModel):
    type: Literal["login_failure", "connection"]
    source_ip: IPvAnyAddress
    destination_ip: IPvAnyAddress
    port: Optional[int] = Field(
        default=None, ge=1, le=65535
    )


@app.get("/")
async def dashboard():
    return FileResponse(BASE_DIR / "dashboard.html")


@app.post("/events")
async def receive_event(event: SecurityEvent):

    global total_events

    if event.type == "connection" and event.port is None:
        raise HTTPException(
            status_code=422,
            detail="Connection events require a port"
        )

    total_events += 1

    data = {
        "type": event.type,
        "source_ip": str(event.source_ip),
        "destination_ip": str(event.destination_ip),
        "port": event.port
    }

    alert = engine.analyze(data)

    if alert:
        alerts.appendleft(alert)

    return {
        "status": "processed",
        "alert": alert
    }


@app.get("/alerts")
async def get_alerts():
    return list(alerts)


@app.get("/stats")
async def get_stats():
    return {
        "total_events": total_events,
        "total_alerts": len(alerts),
        "status": "online"
    }
