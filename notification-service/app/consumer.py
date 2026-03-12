import os
import json
import time
from kafka import KafkaConsumer
from sqlalchemy.orm import Session

from .database import SessionLocal
from .models import DiseasePrediction

KAFKA_HOST = os.getenv("KAFKA_HOST", "localhost")
KAFKA_PORT = os.getenv("KAFKA_PORT", "9092")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def main():
    consumer = KafkaConsumer(
        "disease.events",
        bootstrap_servers=f"{KAFKA_HOST}:{KAFKA_PORT}",
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="notification-service-group",
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    )

    print("Notification service started, listening for disease.events")
    for message in consumer:
        try:
            event = message.value
            pred_id = event.get("pred_id")
            healthy = event.get("healthy")

            # fetch from DB
            db = next(get_db())
            pred = db.query(DiseasePrediction).filter(DiseasePrediction.id == pred_id).first()
            if not pred:
                print(f"prediction {pred_id} not found in db")
                continue

            print("\nNEW PREDICTION RECEIVED")
            print(f"Prediction ID: {pred.id}")
            print(f"Disease: {pred.prediction_detail}")
            print(f"Healthy: {pred.healthy}")
        except Exception as e:
            print(f"error in consumer loop: {e}")
            time.sleep(1)


if __name__ == "__main__":
    main()
