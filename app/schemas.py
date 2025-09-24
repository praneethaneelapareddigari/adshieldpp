from pydantic import BaseModel, Field
from typing import Dict, Any
from datetime import datetime

class EventIn(BaseModel):
    event_id: str
    timestamp: datetime
    ip: str
    user_agent: str
    publisher_id: str
    campaign_id: str
    features: Dict[str, Any]

class DecisionOut(BaseModel):
    event_id: str
    is_fraud: bool
    score: float = Field(ge=0.0, le=1.0)
    reason: str
