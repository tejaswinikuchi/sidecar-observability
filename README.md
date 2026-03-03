# Implementing Centralized Logging and Metrics Collection using the Sidecar Pattern (Docker)

##  Project Overview

This project demonstrates the implementation of the **Sidecar Pattern** in a multi-service Docker environment to achieve centralized logging and metrics collection.

The primary objective was to ensure that application services remain completely unaware of infrastructure-level observability concerns such as log forwarding and metric enrichment. Instead, these responsibilities are delegated to dedicated sidecar containers.

This design promotes:
- Clean separation of concerns
- Infrastructure abstraction
- Language-agnostic observability
- Scalable microservice architecture

The system consists of three independent services:
- user-service
- product-service
- order-service

Each service is paired with:
- A logging sidecar (for centralized logging)
- A metrics sidecar (for Prometheus-compatible metrics enrichment)

A mock log aggregator service validates the logging pipeline.

---

## Architecture Overview

Each application service runs alongside two sidecars:
[user-service]
├── user-logging-sidecar
└── user-metrics-sidecar

[product-service]
├── product-logging-sidecar
└── product-metrics-sidecar

[order-service]
├── order-logging-sidecar
└── order-metrics-sidecar

[log-aggregator]


### Logging Flow

1. Application writes structured JSON logs to:
   `/var/log/app/app.log`
2. Logging sidecar tails the file (shared volume).
3. Sidecar enriches logs with:
   - service_name
   - environment
4. Enriched logs are sent to the centralized log-aggregator.

### Metrics Flow

1. Each application exposes a local `/metrics` endpoint.
2. Metrics sidecar periodically scrapes the application.
3. Sidecar enriches metrics with:
   - service_name
   - environment
4. Enriched metrics are exposed on a dedicated port for external scraping.

---

##  Design Principles Followed

### 1. Strict Separation of Concerns

Application services:
- Write logs locally.
- Expose raw metrics locally.
- Have no knowledge of external log systems or monitoring tools.

Sidecars:
- Handle log forwarding.
- Handle metrics enrichment.
- Handle external communication.

This ensures the application layer remains clean and infrastructure-agnostic.

---

### 2. Sidecar Pattern Implementation

- Logging sidecars share a named Docker volume with their respective application.
- Metrics sidecars communicate with their applications via Docker network.
- All containers are orchestrated through `docker-compose.yml`.
- Health checks ensure correct startup order.

---

##  How to Run the Project

From the root directory:


docker compose up --build

All services will start automatically.

To stop:
docker compose down

Exposed Ports
Component	            Port
user-service	        3001
product-service	        3002
order-service	        3003
log-aggregator	        8080
user metrics sidecar	9101
product metrics sidecar	9102
order metrics sidecar	9103


### How to Verify Functionality
1. Verify Application Services
http://localhost:3001/health
http://localhost:3002/health
http://localhost:3003/health

2️. Verify Log Aggregation

Trigger logs:

http://localhost:3001/

Then check:

http://localhost:8080/logs

You should see enriched logs:

{
  "level": "info",
  "message": "...",
  "timestamp": "...",
  "service_name": "user-service",
  "environment": "development"
}


3️. Verify Metrics

Open:

http://localhost:9101/metrics
http://localhost:9102/metrics
http://localhost:9103/metrics


You will see enriched Prometheus metrics:
service_health_checks_total{service_name="user-service",environment="development"} 5

## Project Structure
.
├── docker-compose.yml
├── .env.example
├── README.md
│
├── user-service/
├── product-service/
├── order-service/
│
├── logging-sidecar/
├── metrics-sidecar/
└── log-aggregator/

## Environment Variables

All required environment variables are documented in:

.env.example

No secrets are committed to the repository.

## Key Learning Outcomes

Practical implementation of the Sidecar Pattern

Container orchestration using Docker Compose

Centralized log aggregation

Prometheus-compatible metrics enrichment

Volume-based inter-container communication

Health check-based startup sequencing

Clear separation between business logic and infrastructure concerns


## Why Sidecar Pattern?

Embedding logging and monitoring directly inside the application creates tight coupling between business logic and infrastructure concerns.

By externalizing observability into sidecars:

Applications remain lightweight and portable.

Observability can evolve independently.

Infrastructure teams can manage logging/monitoring without touching app code.

The system becomes more maintainable and scalable.

This approach mirrors production-grade cloud-native architecture patterns commonly seen in Kubernetes environments.

## Production Considerations

In a real-world deployment, this architecture can be migrated to Kubernetes Pods, where sidecars share network namespace and volumes naturally. Observability components such as Prometheus and Grafana can scrape the metrics sidecars directly for cluster-level monitoring.

## Final Notes

This implementation focuses on architectural correctness, clean separation of responsibilities, and production-style container orchestration.

The system can be extended further with:

Prometheus

Grafana

Persistent storage

Distributed tracing

But the core objective — implementing centralized logging and metrics collection using the Sidecar Pattern — has been fully achieved.

