MERCHANT_REFERENCE = {
    "MRC-101": {"merchant_name": "Northstar Retail", "merchant_category": "Retail"},
    "MRC-102": {"merchant_name": "Skyline Travel", "merchant_category": "Travel"},
    "MRC-103": {"merchant_name": "HealthFirst Services", "merchant_category": "Healthcare"},
    "MRC-104": {"merchant_name": "CloudByte Software", "merchant_category": "Technology"},
    "MRC-105": {"merchant_name": "Metro Utilities", "merchant_category": "Utilities"},
}

def enrich_event(event: dict, risk_threshold: float) -> dict:
    merchant = MERCHANT_REFERENCE.get(event["merchant_id"], {
        "merchant_name": "Unknown Merchant",
        "merchant_category": "Unknown"
    })

    enriched = {
        **event,
        **merchant,
        "is_high_risk": event["risk_score"] >= risk_threshold,
        "event_date": event["event_ts"][:10],
        "amount_bucket": bucket_amount(event["amount"]),
    }
    return enriched

def bucket_amount(amount: float) -> str:
    if amount < 100:
        return "LOW"
    if amount < 1000:
        return "MEDIUM"
    return "HIGH"
