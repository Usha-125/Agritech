# Plant Disease Detection Platform

This repository contains a complete microservice-based plant disease detection platform. The architecture consists of two Python services communicating over Kafka and using PostgreSQL for storage.

## 🏗️ System Architecture

- **Disease Detection Service**: FastAPI application that accepts image uploads, simulates disease prediction, stores results in PostgreSQL, and publishes events to Kafka.
- **Notification Service**: Python consumer that listens on a Kafka topic, retrieves prediction details from PostgreSQL, and logs notifications.
- **Infrastructure**:
  - PostgreSQL database for storing predictions
  - Apache Kafka (with Zookeeper) for event messaging

All components are orchestrated using `docker-compose`.

## 📦 Docker Setup Instructions

1. Ensure Docker and Docker Compose are installed.
2. From the `plant-disease-system` directory, run:

```sh
docker-compose up --build
```

This will start the following containers:

- `zookeeper` on port 2181
- `kafka` on port 9092
- `postgres` on port 5432
- `disease-service` on port 8000
- `notification-service` (runs headlessly)

## ▶️ Running the System

Once all services are healthy, you can interact with the Disease Detection Service API.

### Example CURL Request

```sh
curl -X POST "http://localhost:8000/predict" \
  -F "file=@/path/to/plant.jpg"
```

Replace `/path/to/plant.jpg` with the path to an image file. The response will look like:

```json
{
  "id": "a1b2c3d4-...",
  "healthy": false,
  "detail": "Powdery Mildew"
}
```

### Notification Service Output Example

The notification service will log messages when it receives events:

```
Notification service started, listening for disease.events

NEW PREDICTION RECEIVED
Prediction ID: a1b2c3d4-...
Disease: Powdery Mildew
Healthy: False
```

## 🛠️ Development Notes

- Configuration values (Postgres/Kafka host and port, etc.) are driven by environment variables defined in each service's `.env` file.
- Database models are defined using SQLAlchemy; migrations are not included for brevity.
- Kafka producer/consumer use `kafka-python`.

You can extend or replace the random prediction logic with a real ML model by updating `disease-service/app/utils.py`.

---

Feel free to explore, test, and expand the platform! 🚀
