import json
from pathlib import Path

METRICS_PATH = Path("monitoring/pipeline_metrics.json")

def main() -> None:
    if not METRICS_PATH.exists():
        raise FileNotFoundError("Run the streaming pipeline first.")

    metrics = json.loads(METRICS_PATH.read_text())
    print("\nPipeline Metrics Summary")
    print("========================")
    for key, value in metrics.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
