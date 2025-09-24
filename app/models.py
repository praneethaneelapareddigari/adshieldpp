from sqlalchemy import Column, BigInteger, String, DateTime, JSON, Boolean, Float, func
from app.database import Base

class Event(Base):
    __tablename__ = "events"
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    event_id = Column(String(50), unique=True, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    ip = Column(String(45), nullable=False)
    user_agent = Column(String(255), nullable=False)
    publisher_id = Column(String(64), nullable=False)
    campaign_id = Column(String(64), nullable=False)
    features = Column(JSON, nullable=False)

class Decision(Base):
    __tablename__ = "decisions"
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    event_id = Column(String(50), nullable=False)
    is_fraud = Column(Boolean, nullable=False)
    score = Column(Float, nullable=False)
    reason = Column(String(255), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
