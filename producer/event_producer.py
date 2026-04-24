import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUTPUT_PATH = Path("data/sample_events/transactions.jsonl")

CHANNELS = ["WEB", "MOBILE", "API", "BRANCH"]
STATUSES = ["APPROVED", "APPROVED", "APPROVED", "DECLINED", "PENDING"]
MERCHANTS = ["MRC-101", "MRC-102", "MRC-103", "MRC-104", "MRC-105"]
CURRENCIES = ["USD"]

def generate_event(index: int) -> dict:
    event_ts = datetime.now(timezone.utc) - timedelta(seconds=random.randint(0, 7200))
    amount = round(random.uniform(5, 5000), 2)
    risk_score = round(random.uniform(1, 99), 2)

    return {
        "event_id": f"EVT-{index:06d}",
        "transaction_id": f"TXN-{index:06d}",
        "customer_id": f"CUST-{random.randint(1000, 1100)}",
        "merchant_id": random.choice(MERCHANTS),
        "amount": amount,
        "currency": random.choice(CURRENCIES),
        "channel": random.choice(CHANNELS),
        "event_ts": event_ts.isoformat().replace("+00:00", "Z"),
        "status": random.choice(STATUSES),
        "risk_score": risk_score
    }

def main(record_count: int = 1000) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    random.seed(42)

    with OUTPUT_PATH.open("w") as file:
        for i in range(1, record_count + 1):
            event = generate_event(i)
            file.write(json.dumps(event) + "\n")

    print(f"Generated {record_count} transaction events at {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
