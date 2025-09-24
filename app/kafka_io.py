from confluent_kafka import Producer, Consumer, KafkaException

def get_producer(bootstrap_servers: str):
    return Producer({"bootstrap.servers": bootstrap_servers})

def get_consumer(bootstrap_servers: str, group_id: str):
    return Consumer({
        "bootstrap.servers": bootstrap_servers,
        "group.id": group_id,
        "auto.offset.reset": "earliest",
    })

def poll_messages(consumer, topics, handle):
    consumer.subscribe(topics)
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                raise KafkaException(msg.error())
            handle(msg)
    finally:
        consumer.close()
