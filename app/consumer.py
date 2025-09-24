import json
from loguru import logger
from sqlalchemy.orm import Session

from app.config import settings
from app.kafka_io import get_consumer
from app.database import SessionLocal
from app.schemas import EventIn
from app.main import ingest_event  # reuse business logic via FastAPI function

def handle_message(msg):
    data = json.loads(msg.value())
    db: Session = SessionLocal()
    try:
        payload = EventIn(**data)
        # Call underlying ingest logic
        return ingest_event(payload, db=db)
    finally:
        db.close()

def run():
    consumer = get_consumer(settings.kafka_brokers, settings.kafka_group_id)
    logger.info("Starting Kafka consumer...")
    from app.kafka_io import poll_messages
    poll_messages(consumer, [settings.kafka_input_topic], handle_message)

if __name__ == "__main__":
    run()
