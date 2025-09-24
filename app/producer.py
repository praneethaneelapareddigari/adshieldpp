import json, time, uuid, random
from datetime import datetime, timezone
from loguru import logger
from app.config import settings
from app.kafka_io import get_producer

def sample_event():
    feats = {
        "click_rate": random.choice([random.uniform(0.05, 0.3), random.uniform(0.95, 1.0)]),
        "view_to_click": random.uniform(0.0, 1.5),
        "ua_entropy": random.uniform(0.03, 0.95),
        "publisher_ctr": random.uniform(0.05, 0.9),
        "geo_distance": random.uniform(0.0, 2.0),
    }
    return {
        "event_id": str(uuid.uuid4())[:12],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "ip": random.choice(["10.0.0.5", "172.16.2.1", "8.8.8.8", "203.0.113.9"]),
        "user_agent": random.choice(["Mozilla/5.0", "curl/8.0", "bot/1.0"]),
        "publisher_id": random.choice(["pub-1", "pub-2", "pub-3"]),
        "campaign_id": random.choice(["cmp-1", "cmp-2"]),
        "features": feats
    }

def run(rate_per_sec=50):
    p = get_producer(settings.kafka_brokers)
    topic = settings.kafka_input_topic
    logger.info(f"Producing to {topic} at ~{rate_per_sec} events/sec")
    try:
        while True:
            ev = sample_event()
            p.produce(topic, json.dumps(ev).encode("utf-8"))
            p.poll(0)
            time.sleep(1.0 / rate_per_sec)
    except KeyboardInterrupt:
        logger.info("Stopped producer")

if __name__ == "__main__":
    run()
