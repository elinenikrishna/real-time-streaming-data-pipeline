# Streaming Architecture

## Objective

Build a realistic streaming data platform pattern for transaction analytics and risk monitoring.

## Flow

1. Transaction event producer generates JSON payloads.
2. Event stream stores incoming messages.
3. Consumer reads events from the stream.
4. Streaming transformation job validates and enriches records.
5. Bad records are separated into rejected output.
6. Good records are written into analytics-ready output.
7. Monitoring metrics are generated for operations.

## Production Mapping

| Portfolio Component | Production Equivalent |
|---|---|
| Producer script | Kafka producer / Kinesis producer / Pub/Sub publisher |
| JSONL input | Kafka topic / event stream |
| Streaming pipeline | Spark Structured Streaming / Dataflow / Databricks |
| Output files | S3 / ADLS / GCS / BigQuery / Snowflake |
| Metrics JSON | CloudWatch / Grafana / Prometheus |

## Scalability Considerations

- Partition topics by customer or merchant ID.
- Use checkpointing for exactly-once processing patterns.
- Separate rejected records for audit and replay.
- Use schema registry for event contract enforcement.
- Monitor consumer lag, throughput, and failure rates.
