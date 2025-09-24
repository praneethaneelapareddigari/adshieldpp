# AdShield++ – Fraud Detection in Ad Events

A production-style fraud detection microservice for ad-tech. Built with **FastAPI**, **Kafka**, **PostgreSQL**, **Redis**, and a lightweight **ML anomaly model**. Ships with **Docker Compose** for local dev and **GitHub Actions** for CI. Ready for **AWS ECS (Fargate)**.

![Architecture](screenshots/architecture.png)
![Latency](screenshots/latency.png)
![Throughput](screenshots/throughput.png)
![API Example](screenshots/api-example.png)
![Dashboard](screenshots/dashboard.png)

---

## 1) Features
- Real-time ingest endpoint with idempotency via Redis.
- Kafka producer/consumer stubs to simulate 100K+ events/sec patterns.
- Hybrid detection: rules + IsolationForest anomaly score.
- PostgreSQL persistence with Alembic migrations.
- Dockerized stack (Postgres, Redis, Zookeeper/Kafka, App).
- CI pipeline (pytest + docker build).
- ECS task definition sample for cloud deploy.

## 2) Quick Start (Local)

```bash
# 1) Clone & configure
cp .env.example .env

# 2) Bootstrap containers
docker compose up -d --build

# 3) Run DB migrations (in a new shell)
docker compose exec app alembic upgrade head

# 4) Health check
curl -s localhost:8080/health | jq

# 5) Send a sample event
curl -s -X POST localhost:8080/ingest   -H 'Content-Type: application/json'   -d @examples/sample_event.json | jq
```

## 3) Project Structure
```
adshieldpp/
 ├─ app/
 │   ├─ main.py          # FastAPI, /ingest endpoint
 │   ├─ rules.py         # Rule-based heuristics
 │   ├─ ml.py            # IsolationForest model loader/scorer
 │   ├─ kafka_io.py      # Kafka helpers
 │   ├─ producer.py      # Sample producer
 │   ├─ consumer.py      # Consumer wiring -> ingest logic
 │   ├─ cache.py         # Redis helpers
 │   ├─ config.py        # Pydantic settings
 │   ├─ database.py      # SQLAlchemy engine/session
 │   ├─ models.py        # ORM models
 │   └─ schemas.py       # Pydantic schemas
 ├─ alembic/             # DB migrations
 ├─ deploy/              # ECS task def
 ├─ docker/              # Dockerfile
 ├─ model/               # Model artifacts
 ├─ tests/               # Pytests
 ├─ .github/workflows/   # CI
 ├─ docker-compose.yml
 ├─ requirements.txt
 ├─ .env.example
 └─ README.md
```

## 4) Example Request/Response

### Request
```json
{
  "event_id": "evt-12345",
  "timestamp": "2025-09-24T07:15:00Z",
  "ip": "10.0.0.15",
  "user_agent": "Mozilla/5.0",
  "publisher_id": "pub-42",
  "campaign_id": "cmp-99",
  "features": {
    "click_rate": 0.98,
    "view_to_click": 1.1,
    "ua_entropy": 0.07,
    "publisher_ctr": 0.85,
    "geo_distance": 0.08
  }
}
```

### Response
```json
{
  "event_id": "evt-12345",
  "is_fraud": true,
  "score": 0.86,
  "reason": "rules:suspicious_ip_space,extreme_click_rate,low_ua_entropy|ml:0.79"
}
```

## 5) Kafka Workflows (Optional Local Demo)
- Start a producer that pushes random events:
  ```bash
  docker compose exec app python -m app.producer
  ```
- Start a consumer that processes from Kafka:
  ```bash
  docker compose exec app python -m app.consumer
  ```

## 6) Testing & CI
```bash
python -m pytest -q
```
CI runs on every push/PR and builds a Docker image.

## 7) Deploying to AWS ECS (Fargate)
- Push your app image to ECR and update `deploy/ecs-task-def.json`.
- Create a service with Fargate in your VPC (ALB -> target group -> service).
- Provide Secrets for `DATABASE_URL`, `REDIS_URL`, and Kafka brokers via SSM or Secrets Manager.

## 8) Observability
- The screenshots show synthetic latency/P99 and throughput trends generated from test runs.
- Integrate real dashboards with CloudWatch/Grafana in production.

## 9) Security Notes
- Use HTTPS (via ALB/NLB) and restrict security groups.
- Use VPC endpoints for Postgres/Redis/Kafka if managed.
- Rotate `SECRET_KEY` and model artifacts via CI secrets.

---

**Made for portfolio demonstration – realistic, cloud-ready, and fully reproducible.**
