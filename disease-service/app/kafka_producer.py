import os
import json
from kafka import KafkaProducer

KAFKA_HOST = os.getenv("KAFKA_HOST", "localhost")
KAFKA_PORT = os.getenv("KAFKA_PORT", "9092")

producer = KafkaProducer(
    bootstrap_servers=f"{KAFKA_HOST}:{KAFKA_PORT}",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


def publish_prediction(pred_id, healthy):
    topic = "disease.events"
    event = {"pred_id": str(pred_id), "healthy": healthy}
    producer.send(topic, event)
    producer.flush()
