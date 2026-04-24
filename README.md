# Real-Time Streaming Data Pipeline

Enterprise-style streaming data engineering project that demonstrates real-time transaction event ingestion, validation, enrichment, risk scoring, and analytics-ready output generation.

> This is a portfolio-grade simulation project built to demonstrate Kafka-style event streaming, Spark Structured Streaming design patterns, data quality checks, monitoring, and scalable real-time pipeline architecture without exposing any private client data.

## Business Problem

Financial and digital platforms process thousands of events every minute. Business and risk teams need near real-time visibility into transaction volume, declined transactions, merchant activity, and high-risk behavior.

This project simulates a real-time banking transaction pipeline that ingests JSON events, validates payloads, enriches records, flags risky transactions, and prepares output for analytics and downstream reporting.

## Architecture

```text
Transaction Event Generator
        |
        v
Kafka Topic / Event Stream
        |
        v
Streaming Consumer
        |
        v
Spark Structured Streaming Job
        |
        v
Validation + Enrichment + Risk Flagging
        |
        v
Data Lake Output / Analytics Layer
        |
        v
Monitoring + Quality Reports
```

## What This Project Demonstrates

- Real-time event pipeline architecture
- Kafka producer and consumer patterns
- Spark Structured Streaming design
- JSON schema validation
- Event enrichment logic
- Data quality checks
- Risk flagging logic
- Checkpointing and fault-tolerant design
- Monitoring metrics and operational logs
- Enterprise-style repository structure

## Tech Stack

- Python
- Kafka architecture pattern
- PySpark / Spark Structured Streaming design
- JSON event processing
- Docker-ready configuration
- Data quality framework
- Monitoring metrics
- Pytest-ready testing structure

## Repository Structure

```text
real-time-streaming-data-pipeline/
 ├── producer/             # transaction event generator
 ├── consumer/             # stream consumer simulation
 ├── spark_jobs/           # structured streaming pipeline logic
 ├── configs/              # pipeline configuration
 ├── data/                 # sample input/output data
 ├── docs/                 # architecture and operational design
 ├── monitoring/           # metrics and logging helpers
 ├── tests/                # unit tests
 └── README.md
```

## Key Features

- Generates realistic transaction events
- Validates required fields and data types
- Detects duplicate event IDs
- Flags high-risk transactions
- Enriches transactions with merchant category data
- Writes analytics-ready output locally
- Produces monitoring metrics for pipeline observability

## Example Event

```json
{
  "event_id": "EVT-000001",
  "transaction_id": "TXN-000001",
  "customer_id": "CUST-1001",
  "merchant_id": "MRC-101",
  "amount": 256.75,
  "currency": "USD",
  "channel": "MOBILE",
  "event_ts": "2026-01-01T10:15:22Z",
  "status": "APPROVED",
  "risk_score": 41.2
}
```

## Quick Start

### 1. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate transaction events

```bash
python -m producer.event_producer
```

### 4. Run consumer simulation

```bash
python -m consumer.event_consumer
```

### 5. Run streaming transformation simulation

```bash
python -m spark_jobs.streaming_pipeline
```

### 6. Run tests

```bash
pytest
```

## Output

The project writes processed output to:

```text
data/output/processed_transactions.jsonl
data/output/rejected_transactions.jsonl
monitoring/pipeline_metrics.json
```

## Enterprise Design Notes

This project follows patterns used in production streaming systems:

- event ID based duplicate detection
- schema validation before transformation
- bad record isolation
- checkpoint-inspired state tracking
- pipeline metrics output
- separation of producer, consumer, streaming job, and monitoring logic
- clear documentation for scaling and operations

## Production Extension

This local project can be extended into a production cloud streaming pipeline:

| Local Component | AWS Equivalent | GCP Equivalent | Azure Equivalent |
|---|---|---|---|
| Event generator | Kafka producer / Kinesis Producer | Pub/Sub Publisher | Event Hubs Producer |
| Event stream | MSK / Kinesis | Pub/Sub | Event Hubs |
| Streaming job | EMR / Glue Streaming | Dataflow | Databricks / Stream Analytics |
| Output files | S3 | Cloud Storage / BigQuery | ADLS / Synapse |
| Monitoring | CloudWatch | Cloud Monitoring | Azure Monitor |

## Future Enhancements

- Add Docker Compose Kafka setup
- Add real Kafka broker integration
- Add Spark cluster execution
- Add S3/BigQuery output connectors
- Add Airflow orchestration
- Add Grafana dashboard
- Add fraud model scoring layer
