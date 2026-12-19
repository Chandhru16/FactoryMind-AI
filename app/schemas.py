from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class SensorReading(BaseModel):
    machine_id: str = "M-001"
    temperature: float = Field(ge=0, le=200)
    vibration: float = Field(ge=0, le=30)
    production_rate: float = Field(ge=0, le=100)
    timestamp: datetime = Field(default_factory=utc_now)


class AgentMessage(BaseModel):
    sender: str
    recipient: str
    message_type: str
    content: dict[str, Any]
    timestamp: datetime = Field(default_factory=utc_now)


class SimulationRequest(BaseModel):
    scenario: str = Field(default="abnormal", pattern="^(normal|abnormal|critical)$")
    machine_id: str = "M-001"


class ApprovalRequest(BaseModel):
    approved: bool
    reviewer: str = "Factory Supervisor"
