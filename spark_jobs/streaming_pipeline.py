import json
from pathlib import Path
from configs.pipeline_config_loader import load_config
from monitoring.metrics import PipelineMetrics
from spark_jobs.schema import validate_event
from spark_jobs.enrichment import enrich_event

def process_stream() -> None:
    config = load_config()

    source_path = Path(config["source_events"])
    processed_path = Path(config["processed_output"])
    rejected_path = Path(config["rejected_output"])
    metrics_path = Path(config["metrics_output"])

    if not source_path.exists():
        raise FileNotFoundError("Missing source events. Run: python -m producer.event_producer")

    processed_path.parent.mkdir(parents=True, exist_ok=True)
    rejected_path.parent.mkdir(parents=True, exist_ok=True)

    seen_event_ids = set()
    metrics = PipelineMetrics()

    with source_path.open() as source, processed_path.open("w") as processed, rejected_path.open("w") as rejected:
        for line in source:
            metrics.total_events += 1
            event = json.loads(line)

            if event["event_id"] in seen_event_ids:
                metrics.duplicate_events += 1
                metrics.rejected_events += 1
                rejected.write(json.dumps({"event": event, "errors": ["Duplicate event_id"]}) + "\n")
                continue

            seen_event_ids.add(event["event_id"])

            is_valid, errors = validate_event(
                event,
                config["required_fields"],
                config["supported_currencies"]
            )

            if not is_valid:
                metrics.rejected_events += 1
                rejected.write(json.dumps({"event": event, "errors": errors}) + "\n")
                continue

            enriched_event = enrich_event(event, config["risk_threshold"])

            if enriched_event["is_high_risk"]:
                metrics.high_risk_events += 1

            if enriched_event["status"] == "APPROVED":
                metrics.approved_events += 1
            elif enriched_event["status"] == "DECLINED":
                metrics.declined_events += 1
            elif enriched_event["status"] == "PENDING":
                metrics.pending_events += 1

            metrics.processed_events += 1
            processed.write(json.dumps(enriched_event) + "\n")

    metrics.write(metrics_path)
    print(f"Processed events written to {processed_path}")
    print(f"Rejected events written to {rejected_path}")
    print(f"Metrics written to {metrics_path}")

if __name__ == "__main__":
    process_stream()
