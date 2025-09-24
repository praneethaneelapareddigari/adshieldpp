from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import datetime
from loguru import logger

from app.config import settings
from app.database import get_db
from app import models
from app.schemas import EventIn, DecisionOut
from app.rules import apply_rules
from app.ml import load_model, score_anomaly
from app.cache import get as cache_get, setex as cache_set

app = FastAPI(title="AdShield++ – Fraud Detection in Ad Events", version="1.0.0")

# Pre-load model on startup
MODEL = load_model(settings.model_path)

@app.get("/health")
def health():
    return {"status": "ok", "env": settings.app_env}

@app.post("/ingest", response_model=DecisionOut)
def ingest_event(payload: EventIn, db: Session = Depends(get_db)):
    # Idempotency via redis cache
    cache_key = f"decision:{payload.event_id}"
    cached = cache_get(cache_key)
    if cached:
        return JSONResponse(content=eval(cached))  # safe enough for controlled content

    # Persist raw event
    evt = models.Event(
        event_id=payload.event_id,
        timestamp=payload.timestamp,
        ip=payload.ip,
        user_agent=payload.user_agent,
        publisher_id=payload.publisher_id,
        campaign_id=payload.campaign_id,
        features=payload.features,
    )
    db.add(evt)
    try:
        db.commit()
    except Exception as e:
        db.rollback()
        logger.exception("DB commit failed")
        raise HTTPException(status_code=400, detail=str(e))

    # Rule-based
    is_fraud_rules, reason_rules, score_rules = apply_rules(payload.model_dump())

    # ML anomaly score
    score_ml = score_anomaly(payload.features)
    score = max(score_rules, score_ml)
    is_fraud = score >= settings.model_threshold
    reason = "rules:" + reason_rules + f"|ml:{score_ml:.2f}"

    # Save decision
    dec = models.Decision(event_id=payload.event_id, is_fraud=is_fraud, score=float(score), reason=reason)
    db.add(dec)
    db.commit()

    out = DecisionOut(event_id=payload.event_id, is_fraud=is_fraud, score=float(score), reason=reason).model_dump()
    cache_set(cache_key, 3600, repr(out))
    return JSONResponse(content=out)
