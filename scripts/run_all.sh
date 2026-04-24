#!/usr/bin/env bash
set -e

python -m producer.event_producer
python -m consumer.event_consumer
python -m spark_jobs.streaming_pipeline
python -m monitoring.summarize_metrics
