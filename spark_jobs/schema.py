from datetime import datetime

def validate_event(event: dict, required_fields: list[str], supported_currencies: list[str]) -> tuple[bool, list[str]]:
    errors = []

    for field in required_fields:
        if field not in event or event[field] in (None, ""):
            errors.append(f"Missing required field: {field}")

    if errors:
        return False, errors

    if not isinstance(event.get("amount"), (int, float)) or event["amount"] < 0:
        errors.append("Invalid amount")

    if event.get("currency") not in supported_currencies:
        errors.append("Unsupported currency")

    if event.get("status") not in {"APPROVED", "DECLINED", "PENDING", "REVERSED"}:
        errors.append("Invalid status")

    if not isinstance(event.get("risk_score"), (int, float)) or not (0 <= event["risk_score"] <= 100):
        errors.append("Invalid risk_score")

    try:
        datetime.fromisoformat(event["event_ts"].replace("Z", "+00:00"))
    except Exception:
        errors.append("Invalid event_ts")

    return len(errors) == 0, errors
