from spark_jobs.schema import validate_event

def test_valid_event_passes_validation():
    event = {
        "event_id": "EVT-1",
        "transaction_id": "TXN-1",
        "customer_id": "CUST-1",
        "merchant_id": "MRC-101",
        "amount": 100.0,
        "currency": "USD",
        "channel": "MOBILE",
        "event_ts": "2026-01-01T10:00:00Z",
        "status": "APPROVED",
        "risk_score": 25.5
    }

    valid, errors = validate_event(event, ["event_id", "transaction_id", "customer_id", "merchant_id", "amount", "currency", "channel", "event_ts", "status", "risk_score"], ["USD"])
    assert valid is True
    assert errors == []

def test_invalid_amount_fails_validation():
    event = {
        "event_id": "EVT-1",
        "transaction_id": "TXN-1",
        "customer_id": "CUST-1",
        "merchant_id": "MRC-101",
        "amount": -1,
        "currency": "USD",
        "channel": "MOBILE",
        "event_ts": "2026-01-01T10:00:00Z",
        "status": "APPROVED",
        "risk_score": 25.5
    }

    valid, errors = validate_event(event, ["event_id", "transaction_id", "customer_id", "merchant_id", "amount", "currency", "channel", "event_ts", "status", "risk_score"], ["USD"])
    assert valid is False
    assert "Invalid amount" in errors
