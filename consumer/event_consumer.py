import json
from pathlib import Path

SOURCE_PATH = Path("data/sample_events/transactions.jsonl")

def read_events(limit: int = 10):
    if not SOURCE_PATH.exists():
        raise FileNotFoundError("Run producer first: python -m producer.event_producer")

    with SOURCE_PATH.open() as file:
        for idx, line in enumerate(file):
            if idx >= limit:
                break
            yield json.loads(line)

def main() -> None:
    print("Consumer simulation reading transaction events...")
    for event in read_events(limit=10):
        print(event)

if __name__ == "__main__":
    main()
